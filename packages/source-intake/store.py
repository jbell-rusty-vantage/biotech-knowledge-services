"""Write existing source_intake tables and the two private buckets."""

import hashlib
import json
from urllib.parse import quote

from extract import PUBLISHER, STREAM, chunks
from psycopg.types.json import Jsonb

WRITER = "human-upgrade-intake-v2"
PREFIX = f"{PUBLISHER}/{STREAM}"


def digest(data):
    return "sha256:" + hashlib.sha256(data).hexdigest()


def encoded(value):
    return (
        json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    ).encode()


def json_lines(values):
    return "".join(
        json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n"
        for row in values
    ).encode()


class Store:
    def __init__(self, db, session, url, key):
        self.db = db
        self.session = session
        self.base = url.rstrip("/") + "/storage/v1/object/"
        self.headers = {"apikey": key, "Authorization": "Bearer " + key}
        self.uploads = 0

    def put(self, bucket, key, data, mime):
        response = self.session.post(
            self.base + bucket + "/" + quote(key, safe="/"),
            data=data,
            headers={**self.headers, "Content-Type": mime, "x-upsert": "true"},
            timeout=(10, 90),
            allow_redirects=False,
        )
        if response.status_code not in (200, 201):
            raise RuntimeError(
                f"Storage write for {bucket}/{key} returned HTTP {response.status_code}"
            )
        self.uploads += 1

    def publish(self, aid, key, data, mime):
        h = digest(data)
        current = self.db.execute(
            """select p.content_hash from published_object p join storage.objects o
            on o.bucket_id=p.bucket and o.name=p.key where p.bucket='media-streams' and p.key=%s""",
            (key,),
        ).fetchone()
        if current and current["content_hash"] == h:
            return
        self.put("media-streams", key, data, mime)
        self.db.execute(
            """insert into published_object(bucket,key,content_hash,byte_size,writer,asset_id)
            values('media-streams',%s,%s,%s,%s,%s) on conflict(bucket,key) do update set
            content_hash=excluded.content_hash, byte_size=excluded.byte_size, writer=excluded.writer,
            asset_id=excluded.asset_id, published_at=now()""",
            (key, h, len(data), WRITER, aid),
        )

    def capture(self, aid, role, url, response, run):
        data, mime = (
            response.content,
            response.headers.get("Content-Type", "application/octet-stream"),
        )
        h = digest(data)
        key = "sha256/" + h.split(":")[1]
        exists = self.db.execute(
            "select 1 from storage.objects where bucket_id='source-intake' and name=%s",
            (key,),
        ).fetchone()
        if not exists:
            self.put("source-intake", key, data, mime)
        self.db.execute(
            """insert into blob(content_hash,byte_size,content_type,storage_key,uploaded_at)
            values(%s,%s,%s,%s,now()) on conflict(content_hash) do update set storage_key=excluded.storage_key,
            uploaded_at=now() where blob.uploaded_at is null or blob.storage_key is null""",
            (h, len(data), mime, key),
        )
        if not self.db.execute(
            "select 1 from capture where asset_id=%s and role=%s and content_hash=%s and request_uri=%s",
            (aid, role, h, url),
        ).fetchone():
            self.db.execute(
                """insert into capture(stream_id,asset_id,sync_run_id,role,request_uri,http_status,
                content_type,content_hash,etag,last_modified,outcome) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,'COMPLETE')""",
                (
                    STREAM,
                    aid,
                    run,
                    role,
                    url,
                    response.status_code,
                    mime,
                    h,
                    response.headers.get("ETag"),
                    response.headers.get("Last-Modified"),
                ),
            )
        return h

    def projections(self, aid, record):
        db = self.db
        for table in ("asset_link", "asset_party", "asset_chapter", "asset_sponsor"):
            db.execute(f"delete from {table} where asset_id=%s", (aid,))
        with db.cursor() as cur:
            cur.executemany(
                "insert into asset_chapter(asset_id,ordinal,start_seconds,title,description) values(%s,%s,%s,%s,%s)",
                [
                    (aid, c["ordinal"], c["startSeconds"], c["title"], c["description"])
                    for c in record["chapters"]
                ],
            )
            cur.executemany(
                "insert into asset_link(asset_id,ordinal,rel,url,label,section,domain,discount_code) values(%s,%s,%s,%s,%s,%s,%s,%s)",
                [
                    (
                        aid,
                        i,
                        l["rel"],
                        l["url"],
                        l["label"],
                        l["section"],
                        l["domain"],
                        l.get("discountCode"),
                    )
                    for i, l in enumerate(record["links"])
                ],
            )
            cur.executemany(
                "insert into asset_sponsor(asset_id,placement,name,domain,url,discount_code,offer_text) values(%s,%s,%s,%s,%s,%s,%s)",
                [
                    (
                        aid,
                        s["placement"],
                        s["name"],
                        s.get("domain"),
                        s.get("url"),
                        s.get("discountCode"),
                        s.get("offerText"),
                    )
                    for s in record["sponsors"]
                ],
            )
            cur.executemany(
                "insert into asset_party(asset_id,role,name,evidence) values(%s,%s,%s,%s)",
                [(aid, p["role"], p["name"], p["evidence"]) for p in record["people"]],
            )

    def prepare(self, aid, base, record, response, text):
        tr = record["media"]["transcript"]
        raw_hash, text_hash = digest(response.content), digest(text.encode())
        extractor = tr["format"] + "-text-v1"
        parts = list(chunks(text, record["chapters"]))
        timed = any(c["mediaStartSeconds"] is not None for c in parts)
        sections = [
            {
                "ordinal": 0,
                "heading": None,
                "startOffset": 0,
                "endOffset": len(text),
                "mediaStartSeconds": parts[0]["mediaStartSeconds"],
                "mediaEndSeconds": parts[-1]["mediaEndSeconds"],
            }
        ]
        tid = self.db.execute(
            """insert into transcript(asset_id,content_hash,text_basis,format,extractor_version,normalization_version,
            text,text_hash,word_count,has_timecodes,sections) values(%s,%s,%s,%s,%s,'nfc-ws-v2',%s,%s,%s,%s,%s)
            on conflict(asset_id,text_hash,extractor_version) do update set content_hash=excluded.content_hash returning id""",
            (
                aid,
                raw_hash,
                tr["textBasis"],
                tr["format"],
                extractor,
                text,
                text_hash,
                len(text.split()),
                timed,
                Jsonb(sections),
            ),
        ).fetchone()["id"]
        with self.db.cursor() as cur:
            cur.executemany(
                """insert into chunk(transcript_id,asset_id,chunk_index,start_offset,end_offset,
                media_start_seconds,media_end_seconds,section_ordinal,chapter_ordinal,text,token_count,chunker_version,speaker_labels)
                values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,'word-window-v1:350',%s)
                on conflict(transcript_id,chunk_index) do update set chapter_ordinal=excluded.chapter_ordinal""",
                [
                    (
                        tid,
                        aid,
                        c["chunkIndex"],
                        c["startOffset"],
                        c["endOffset"],
                        c["mediaStartSeconds"],
                        c["mediaEndSeconds"],
                        0,
                        c["chapterOrdinal"],
                        c["text"],
                        c["tokenCount"],
                        c["speakerLabels"],
                    )
                    for c in parts
                ],
            )
        info = {
            "writer": WRITER,
            "transcriptId": str(tid),
            "textBasis": tr["textBasis"],
            "format": tr["format"],
            "extractorVersion": extractor,
            "normalizationVersion": "nfc-ws-v2",
            "sourceHash": raw_hash,
            "textHash": text_hash,
            "words": len(text.split()),
            "hasTimecodes": timed,
            "reviewNote": None,
            "sections": sections,
        }
        for name, data, mime in [
            ("transcript.json", encoded(info), "application/json"),
            ("normalized.txt", text.encode(), "text/plain"),
            ("chunks.jsonl", json_lines(parts), "application/x-ndjson"),
            (
                "source." + tr["format"],
                response.content,
                response.headers.get("Content-Type", "application/octet-stream"),
            ),
        ]:
            self.publish(aid, base + "/transcript/" + name, data, mime)

    def write(self, record, captures, normalized, run):
        db = self.db
        external = record["externalId"]
        db.execute(
            "select pg_advisory_xact_lock(hashtextextended(%s,0))",
            (STREAM + "/" + external,),
        )
        previous = db.execute(
            "select * from asset where stream_id=%s and external_id=%s for update",
            (STREAM, external),
        ).fetchone()
        if (
            previous
            and previous["modified_at"]
            and previous["modified_at"].isoformat()[:19] > record["modifiedAt"][:19]
        ):
            return False
        h = digest(encoded(record))
        if previous and previous["record_hash"] == h:
            return False
        media, tr = record["media"], record["media"].get("transcript") or {}
        status = "prepared" if normalized else "extracted"
        # A changed publisher record can supersede a derivation. Its old transcript,
        # review decisions, chunks, revisions and captures remain addressable by ID.
        detail = tr.get("reviewNote")
        aid = db.execute(
            """insert into asset(stream_id,publisher_id,external_id,canonical_url,slug,title,episode_number,
            published_at,modified_at,duration_seconds,audio_url,transcript_url,transcript_format,record,record_hash,
            extractor_version,status,status_detail,transcript_access,transcript_basis,last_changed_at)
            values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,now())
            on conflict(stream_id,external_id) do update set canonical_url=excluded.canonical_url,slug=excluded.slug,
            title=excluded.title,episode_number=excluded.episode_number,published_at=excluded.published_at,
            modified_at=excluded.modified_at,duration_seconds=excluded.duration_seconds,audio_url=excluded.audio_url,
            transcript_url=excluded.transcript_url,transcript_format=excluded.transcript_format,record=excluded.record,
            record_hash=excluded.record_hash,extractor_version=excluded.extractor_version,status=excluded.status,
            status_detail=excluded.status_detail,transcript_access=excluded.transcript_access,transcript_basis=excluded.transcript_basis,
            last_seen_at=now(),last_changed_at=now() returning id""",
            (
                STREAM,
                PUBLISHER,
                external,
                record["canonicalUrl"],
                record["slug"],
                record["title"],
                record["episodeNumber"],
                record["publishedAt"],
                record["modifiedAt"],
                media["durationSeconds"],
                media["audioUrl"],
                tr.get("url"),
                tr.get("format"),
                Jsonb(record),
                h,
                record["extraction"]["extractorVersion"],
                status,
                detail,
                tr.get("access"),
                tr.get("textBasis") if not detail else None,
            ),
        ).fetchone()["id"]
        observed = {
            role: {"hash": self.capture(aid, role, url, response, run), "url": url}
            for role, (url, response) in captures.items()
        }
        self.projections(aid, record)
        db.execute(
            """insert into rendition(stream_id,platform_id,work_id,item_asset_id,url,title,duration_seconds,
            published_at,match_method,confidence) values(%s,%s,%s,%s,%s,%s,%s,%s,'self',1)
            on conflict(stream_id,platform_id) do update set url=excluded.url,title=excluded.title,
            duration_seconds=excluded.duration_seconds,published_at=excluded.published_at""",
            (
                STREAM,
                external,
                aid,
                aid,
                record["canonicalUrl"],
                record["title"],
                media["durationSeconds"],
                record["publishedAt"],
            ),
        )
        raw_rows = db.execute(
            """select distinct on(c.role) c.id,c.role,c.content_hash,c.request_uri,b.storage_key
            from capture c join blob b using(content_hash) cross join (select %s::jsonb as observed) x
            where c.asset_id=%s and c.outcome='COMPLETE'
              and (not (x.observed ? c.role) or (c.content_hash=x.observed->c.role->>'hash'
                   and c.request_uri=x.observed->c.role->>'url'))
              and (c.role<>'transcript' or x.observed ? 'transcript')
            order by c.role,c.retrieved_at desc""",
            (Jsonb(observed), aid),
        ).fetchall()
        db.execute(
            """insert into asset_revision(asset_id,record_hash,capture_ids) values(%s,%s,%s)
            on conflict do nothing""",
            (aid, h, [c["id"] for c in raw_rows]),
        )
        raw = [
            {
                "role": c["role"],
                "contentHash": c["content_hash"],
                "requestUri": c["request_uri"],
                "bucket": "source-intake",
                "key": c["storage_key"],
            }
            for c in raw_rows
        ]
        renditions = db.execute(
            """select stream_id as "streamId",platform_id as "platformId",url,match_method as method,confidence
            from rendition where work_id=%s order by stream_id,platform_id""",
            (aid,),
        ).fetchall()
        day = record["publishedAt"][:10]
        base = f"{PREFIX}/works/{day[:4]}/{day}_{record['slug']}"
        self.publish(
            aid,
            base + "/description.md",
            record["descriptionText"].encode(),
            "text/markdown",
        )
        self.publish(
            aid,
            base + "/chapters.json",
            encoded(
                {
                    "writer": WRITER,
                    "extractor": record["extraction"]["extractorVersion"],
                    "chapters": record["chapters"],
                }
            ),
            "application/json",
        )
        if normalized:
            self.prepare(aid, base, record, captures["transcript"][1], normalized)
        self.publish(
            aid,
            base + "/work.json",
            encoded(
                {
                    "writer": WRITER,
                    "workId": str(aid),
                    "status": status,
                    "recordHash": h,
                    "record": record,
                    "renditions": renditions,
                    "raw": raw,
                }
            ),
            "application/json",
        )
        return True

    def index(self):
        self.db.execute(
            "select pg_advisory_xact_lock(hashtextextended(%s,0))", (PREFIX + "/index",)
        )
        rows = self.db.execute(
            """select a.id::text,title,to_char(published_at at time zone 'UTC','YYYY-MM-DD"T"HH24:MI:SS.MS"Z"') as "publishedAt",
                episode_number as "episodeNumber",work_kind as "workKind",canonical_url as url,status,
                stream_id||'/works/'||to_char(published_at at time zone 'UTC','YYYY/YYYY-MM-DD')||'_'||slug as path,
                transcript_basis as transcript,(select count(*) from rendition where work_id=a.id) as renditions
                from asset a where stream_id=%s and merged_into is null order by published_at desc nulls last,external_id""",
            (STREAM,),
        ).fetchall()
        self.publish(
            None,
            PREFIX + "/_index/works.jsonl",
            json_lines(rows),
            "application/x-ndjson",
        )

    def pending_chapter_files(self):
        return self.db.execute(
            """select p.key,a.external_id from published_object p
            join asset a on a.id=p.asset_id where a.stream_id=%s and p.bucket='media-streams'
            and p.key like '%%/chapters.json' and p.writer<>%s
            and exists(select 1 from asset_chapter c where c.asset_id=a.id) order by p.key""",
            (STREAM, WRITER),
        ).fetchall()

    def publish_ranges(self, file):
        self.db.execute(
            "select pg_advisory_xact_lock(hashtextextended(%s,0))",
            (STREAM + "/" + file["external_id"],),
        )
        row = self.db.execute(
            """select a.id,a.extractor_version,a.record->'chapters' chapters
            from published_object p join asset a on p.asset_id=a.id
            where p.bucket='media-streams' and p.key=%s and p.writer<>%s""",
            (file["key"], WRITER),
        ).fetchone()
        if not row:
            return
        ends = {
            c["ordinal"]: c["end_seconds"]
            for c in self.db.execute(
                "select ordinal,end_seconds from asset_chapter_range where asset_id=%s",
                (row["id"],),
            )
        }
        for chapter in row["chapters"]:
            chapter["endSeconds"] = ends[chapter["ordinal"]]
        self.publish(
            row["id"],
            file["key"],
            encoded(
                {
                    "writer": WRITER,
                    "extractor": row["extractor_version"],
                    "chapters": row["chapters"],
                }
            ),
            "application/json",
        )
