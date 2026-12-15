# /// script
# requires-python = ">=3.11"
# dependencies = ["beautifulsoup4>=4.13,<5", "requests>=2.32,<3", "pypdf>=5,<8", "psycopg[binary]>=3.2,<4", "python-dotenv>=1,<2"]
# ///
"""Synchronize only the publisher's Human Upgrade podcast stream."""

import argparse
import copy
import json
import os
import re
import sys
from contextlib import contextmanager
from pathlib import Path
from urllib.parse import urlsplit

import psycopg
import requests
from dotenv import load_dotenv
from extract import (
    FEED,
    POSTS,
    STREAM,
    VERSION,
    chapter_ranges,
    extract,
    mismatched_guest,
    read_feed,
    transcript_text,
)
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb
from requests.adapters import HTTPAdapter
from store import Store, digest
from urllib3.util.retry import Retry

ROOT = Path(__file__).resolve().parents[2]


def session():
    client = requests.Session()
    client.headers["User-Agent"] = "BellLabsSourceIntake"
    retry = Retry(
        total=3,
        backoff_factor=0.8,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET", "HEAD"],
    )
    client.mount("https://", HTTPAdapter(max_retries=retry))
    return client


def get(client, url, **params):
    response = client.get(url, params=params or None, timeout=(12, 90))
    response.raise_for_status()
    return response


def catalog(client):
    result = {}
    page = 1
    while True:
        r = get(
            client,
            POSTS,
            categories=160,
            per_page=100,
            orderby="id",
            order="asc",
            page=page,
            _fields="id,slug,modified_gmt",
        )
        for post in r.json():
            result[str(post["id"])] = post
        if page >= int(r.headers["X-WP-TotalPages"]):
            if not result or len(result) != int(r.headers["X-WP-Total"]):
                raise ValueError("WordPress catalog changed during pagination; retry")
            return result
        page += 1


@contextmanager
def transaction(db):
    with db.transaction():
        db.execute("set local search_path to source_intake, public")
        yield


def load_candidates(db, posts):
    with transaction(db):
        rows = db.execute(
            """select external_id,record is not null as has_record,status_detail,
            to_char(modified_at at time zone 'UTC','YYYY-MM-DD"T"HH24:MI:SS') modified,
            transcript_url,exists(select 1 from transcript t where t.asset_id=a.id
                and t.text_basis='PUBLISHER_TRANSCRIPT' and t.format=a.transcript_format and t.word_count>=50) prepared
            from asset a where stream_id=%s""",
            (STREAM,),
        ).fetchall()
    existing = {r["external_id"]: r for r in rows}
    candidates = []
    for key, post in posts.items():
        old = existing.get(key)
        if (
            not old
            or old["modified"] != post["modified_gmt"]
            or not old["has_record"]
            or (old["transcript_url"] or "").count("https://") > 1
            or (old["transcript_url"] and (not old["prepared"] or old["status_detail"]))
        ):
            candidates.append((post, old))
    ids = [old["external_id"] for _, old in candidates if old]
    if ids:
        with transaction(db):
            for row in db.execute(
                "select external_id,record from asset where stream_id=%s and external_id=any(%s)",
                (STREAM, ids),
            ):
                existing[row["external_id"]]["record"] = row["record"]
    return candidates


def download_url(url):
    # Some published anchors have a duplicated, truncated scheme before the real upload URL.
    embedded = url.find("https://daveasprey.com/wp-content/uploads/", 1)
    if embedded > 0 and re.fullmatch(r"https?://[a-z.]+", url[:embedded]):
        return url[embedded:]
    parsed = urlsplit(url)
    if parsed.hostname == "drive.google.com" and (
        match := re.match(r"/file/d/([\w-]+)/", parsed.path)
    ):
        return (
            "https://drive.usercontent.google.com/download?export=download&id="
            + match[1]
        )
    return url


def fetch_episode(client, post, old, feed, slugs):
    captures = {}
    if (
        old
        and old["record"]
        and old["modified"] == post["modified_gmt"]
        and not (old["status_detail"] or "").startswith(
            ("Publisher-linked transcript", "Transcript retrieval")
        )
    ):
        record = copy.deepcopy(old["record"])
        chapter_ranges(record["chapters"], record["media"]["durationSeconds"])
    else:
        post_url = POSTS + "/" + str(post["id"])
        wp = get(client, post_url)
        detail = wp.json()
        page = get(client, detail["link"])
        captures.update(wp_post=(post_url, wp), episode_page=(detail["link"], page))
        record = extract(detail, page.content, feed)
    tr = record["media"].get("transcript")
    normalized = None
    if tr and tr.get("url"):
        location = download_url(tr["url"])
        try:
            response = get(client, location)
        except requests.RequestException as exc:
            if old and old["prepared"]:
                raise
            code = (
                exc.response.status_code
                if exc.response is not None
                else type(exc).__name__
            )
            tr.update(
                reviewNote=f"Transcript retrieval failed ({code}); will retry.",
                textBasis=None,
            )
            return record, captures, None
        captures["transcript"] = (location, response)
        if location != tr["url"]:
            tr["downloadUrl"] = location
            if tr["url"].count("https://") > 1:
                tr["publisherUrl"], tr["url"] = tr["url"], location
                for link in record["links"]:
                    if link["url"] == tr["publisherUrl"]:
                        link["url"], link["domain"] = (
                            location,
                            urlsplit(location).hostname,
                        )
        fmt, normalized = transcript_text(
            response.content, response.headers.get("Content-Type", ""), response.url
        )
        tr.update(format=fmt, sourceHash=digest(response.content))
        review = mismatched_guest(record, normalized, slugs)
        tr["reviewNote"] = review
        if review:
            record["extraction"]["warnings"] = [review]
            tr["textBasis"] = None
            normalized = None
        else:
            tr["textBasis"] = "PUBLISHER_TRANSCRIPT"
    return record, captures, normalized


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--plan",
        action="store_true",
        help="Compare the entire catalog with Supabase without writing",
    )
    args = parser.parse_args()
    load_dotenv(Path(__file__).with_name(".env"))
    load_dotenv(ROOT / ".env")
    ref = os.environ["BKS_BIOTECH_DB_PROJECT_REF"]
    url = os.environ["BKS_BIOTECH_DB_URL"]
    dsn = os.environ["BKS_BIOTECH_DB_ADMIN_DSN"]
    target = urlsplit(dsn)
    direct = target.hostname == "db." + ref + ".supabase.co"
    pooled = (target.hostname or "").endswith(".pooler.supabase.com") and (
        target.username or ""
    ).endswith("." + ref)
    if not (direct or pooled) or url.rstrip("/") != "https://" + ref + ".supabase.co":
        raise ValueError("Biotech database and Storage project identifiers disagree")
    client = session()
    posts = catalog(client)
    slugs = [p["slug"] for p in posts.values()]
    with psycopg.connect(
        dsn,
        autocommit=True,
        row_factory=dict_row,
        prepare_threshold=None,
        connect_timeout=15,
    ) as db:
        with transaction(db):
            stream = db.execute(
                "select config,feed_url from stream where id=%s and publisher_id='dave-asprey'",
                (STREAM,),
            ).fetchone()
        if (
            not stream
            or stream["config"].get("wpCategoryId") != 160
            or stream["feed_url"] != FEED
        ):
            raise ValueError(
                "Biotech stream registry does not match the publisher configuration"
            )
        jobs = load_candidates(db, posts)
        store = Store(db, session(), url, os.environ["BKS_BIOTECH_DB_SECRET_KEY"])
        with transaction(db):
            chapter_files = store.pending_chapter_files()
        print(
            json.dumps(
                {
                    "catalog": len(posts),
                    "candidates": [p["slug"] for p, _ in jobs],
                    "chapterFiles": len(chapter_files),
                }
            ),
            flush=True,
        )
        if args.plan:
            return 0
        feed = read_feed(get(client, FEED).content) if jobs else None
        counts = {
            "catalog": len(posts),
            "unchanged": len(posts) - len(jobs),
            "updated": 0,
            "review": 0,
            "uploads": 0,
        }
        errors = []
        with transaction(db):
            run = db.execute(
                "insert into sync_run(stream_id,mode,tool_versions) values(%s,'incremental',%s) returning id",
                (STREAM, Jsonb({"extractor": VERSION})),
            ).fetchone()["id"]
        try:
            for post, old in jobs:
                try:
                    record, captures, normalized = fetch_episode(
                        client, post, old, feed, slugs
                    )
                    with transaction(db):
                        changed = store.write(record, captures, normalized, run)
                    counts["updated" if changed else "unchanged"] += 1
                    review = (record["media"].get("transcript") or {}).get("reviewNote")
                    counts["review"] += int(bool(review))
                    if review and review.startswith("Transcript retrieval"):
                        errors.append({"slug": post["slug"], "error": review})
                    print(
                        json.dumps(
                            {
                                "slug": post["slug"],
                                "changed": changed,
                                "chapters": len(record["chapters"]),
                                "sponsors": len(record["sponsors"]),
                                "review": review,
                            }
                        ),
                        flush=True,
                    )
                except Exception as exc:  # noqa: BLE001 -- one publisher item cannot abort the catalog
                    errors.append({"slug": post["slug"], "error": str(exc)})
            # Reconcile the shared index even after an interrupted previous run.
            for file in chapter_files:
                try:
                    with transaction(db):
                        store.publish_ranges(file)
                except (
                    psycopg.Error,
                    requests.RequestException,
                    RuntimeError,
                    KeyError,
                ) as exc:
                    errors.append({"key": file["key"], "error": str(exc)})
            with transaction(db):
                store.index()
        except (psycopg.Error, requests.RequestException, RuntimeError) as exc:
            errors.append({"stage": "publish", "error": str(exc)})
        counts["uploads"] = store.uploads
        with transaction(db):
            db.execute(
                "update sync_run set finished_at=now(),status=%s,counts=%s,errors=%s where id=%s",
                (
                    "partial" if errors else "succeeded",
                    Jsonb(counts),
                    Jsonb(errors),
                    run,
                ),
            )
        print(json.dumps(dict(run=str(run), **counts, errors=errors)), flush=True)
        return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
