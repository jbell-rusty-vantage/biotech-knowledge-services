"""Publisher-specific WorkRecord extraction. Raw publisher bytes are stored separately."""

import re
import unicodedata
from bisect import bisect_right
from email.utils import parsedate_to_datetime
from html import unescape
from io import BytesIO
from pathlib import PurePosixPath
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from bs4 import BeautifulSoup
from pypdf import PdfReader

STREAM = "dave-asprey-human-upgrade"
PUBLISHER = "dave-asprey"
VERSION = "daveasprey-wordpress-v6"
FEED = "https://rss.art19.com/human-upgrade"
POSTS = "https://daveasprey.com/wp-json/wp/v2/posts"
STAMP = r"\d{1,3}:\d{2}(?::\d{2})?"
CHAPTER = re.compile(rf"^\[?({STAMP})\]?\s*(?:[-–—|:]|\s)\s*(.+)$")
TIMECODE = re.compile(rf"\[({STAMP})\]")
HOST_BRANDS = {
    "dangercoffee.com": "Danger Coffee",
    "shopsuppgradelabs.com": "SuppGrade Labs",
    "truedark.com": "TrueDark",
}


def seconds(label):
    if not label:
        return None
    result = 0
    for part in label.split(":"):
        result = result * 60 + int(part)
    return result


def clean(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def words(node):
    return clean(node.get_text()) if node else ""


def lines(node):
    # Breaks inside one paragraph occur in older WordPress chapters.
    for br in node.select("br"):
        br.replace_with("\n")
    blocks = [b for b in node.select("p, li, h2, h3, h4") if not b.select_one("p,li")]
    for block in blocks or [node]:
        for line in block.get_text().splitlines():
            if clean(line):
                yield block, clean(line)


def read_feed(data):
    by_id, by_link = {}, {}
    for item in ET.fromstring(data).findall("./channel/item"):
        enclosure = item.find("enclosure")
        if enclosure is None:
            continue
        url = enclosure.get("url", "")
        match = re.search(r"/episodes/([a-f0-9-]{36})", url, re.IGNORECASE)
        info = {
            "audioUrl": url,
            "audioBytes": int(enclosure.get("length") or 0),
            "durationSeconds": seconds(item.findtext("{*}duration")),
            "guid": item.findtext("guid"),
            "title": item.findtext("title"),
            "episode": item.findtext("{*}episode"),
            "episodeType": item.findtext("{*}episodeType"),
            "keywords": (item.findtext("{*}keywords") or "").split(","),
            "pubDate": parsedate_to_datetime(item.findtext("pubDate")).isoformat(),
        }
        if match:
            by_id[match[1]] = info
        if item.findtext("link"):
            by_link[item.findtext("link").rstrip("/")] = info
    if not by_id and not by_link:
        raise ValueError("ART19 returned an empty catalog")
    return by_id, by_link


def chapter_ranges(chapters, duration):
    for i, chapter in enumerate(chapters):
        end = chapters[i + 1]["startSeconds"] if i + 1 < len(chapters) else duration
        chapter["endSeconds"] = (
            end if end is not None and end > chapter["startSeconds"] else None
        )


def extract(post, page, feed):
    soup = BeautifulSoup(page, "html.parser")
    root = (
        soup.select_one('[data-elementor-type="single-post"]')
        or soup.select_one("article")
        or soup.select_one("main")
    )
    if root is None:
        raise ValueError("Missing episode content")
    editors = root.select(".elementor-widget-text-editor")
    title = words(root.select_one("h1")) or unescape(post["title"]["rendered"])
    url = post["link"]
    meta = post.get("yoast_head_json", {})
    summary = words(editors[0]) if editors else meta.get("description")
    body = (
        editors[1]
        if len(editors) > 1
        else root.select_one(".entry-content") or (editors[0] if editors else None)
    )
    if body is None or not words(body):
        raise ValueError("Missing show notes")
    player = root.select_one("[data-episode-id]")
    player_id = player.get("data-episode-id") if player else None
    item = feed[0].get(player_id) or feed[1].get(url.rstrip("/")) or {}
    duration = item.get("durationSeconds")
    chapters, sponsors, links, sections, learnings, keywords = [], [], [], [], [], []
    notes = []

    def add_links(node, kind, rel, offer=None):
        result = []
        for anchor in node.select("a[href]"):
            href = urljoin(url, anchor["href"])
            parsed = urlsplit(href)
            if parsed.scheme not in ("http", "https"):
                continue
            domain = (parsed.hostname or "").removeprefix("www.")
            code = re.search(
                r"(?i:\bcode)\s+([A-Z\d]{3,})\b|(?i:\buse)\s+([A-Za-z]+\d+)\b",
                offer or "",
            )
            link = {
                "rel": "host_owned_brand"
                if kind == "resources" and domain in HOST_BRANDS
                else rel,
                "url": href,
                "label": words(anchor),
                "section": kind,
                "domain": domain,
                "discountCode": next((v for v in code.groups() if v), None)
                if code
                else None,
            }
            if link not in links:
                links.append(link)
            result.append(link)
        return result

    def sponsor(name, placement, offer, link):
        if name and not any(
            s["name"] == name and s["placement"] == placement for s in sponsors
        ):
            sponsors.append(
                {
                    "name": name,
                    "placement": placement,
                    "offerText": offer,
                    "url": link.get("url"),
                    "domain": link.get("domain"),
                    "discountCode": link.get("discountCode"),
                }
            )

    kind, heading = "body", None
    for node, line in lines(body):
        low = line.lower()
        if re.match(
            r"^(resources|mentioned in this episode|links and resources)\s*:?\s*$", low
        ):
            kind, heading = "resources", line
        elif re.match(
            r"^(you.ll learn|what you.ll learn|in this episode,? you.ll learn)", low
        ):
            kind, heading = "learnings", line
        elif low.startswith("keywords:"):
            kind, heading = "keywords", "Keywords"
            keywords.extend(
                k.strip() for k in line.split(":", 1)[1].split(",") if k.strip()
            )
        elif (
            kind == "learnings"
            and node.name != "li"
            and low.startswith(("dave asprey is", "new episodes"))
        ):
            kind, heading = "boilerplate", "About the show"
        partner = not notes and node.find("a") and re.search(r"discount|\bcode\b", low)
        section = "lead" if partner else kind
        linked = add_links(
            node, section, "episode_partner_offer" if partner else "resource", line
        )
        for link in linked:
            if partner or link["rel"] == "host_owned_brand":
                sponsor(
                    HOST_BRANDS.get(link["domain"], link["domain"].split(".")[0]),
                    "episode_partner" if partner else "host_owned_brand",
                    line,
                    link,
                )
        if kind == "learnings" and node.name == "li":
            learnings.append(line)
        notes.append(line)
        if not sections or sections[-1]["kind"] != section:
            sections.append({"kind": section, "heading": heading, "text": line})
        else:
            sections[-1]["text"] += "\n\n" + line

    wrap = root.select_one(".podcast-timestap-wrap, .podcast-timestamp-wrap")
    if wrap:
        for footer in wrap.select(".podcast-enjoy-the-show"):
            footer.decompose()
        in_sponsors = False
        for node, line in lines(wrap):
            if re.search(
                r"(?:thank.+sponsors|^sponsors?\s*:?\s*$)", line, re.IGNORECASE
            ):
                in_sponsors = True
            elif in_sponsors:
                offer = line.lstrip("–—- ")
                found = add_links(node, "sponsors", "sponsor_offer", offer)
                sponsor(
                    offer.split("|")[0].split(" – ")[0].strip(),
                    "sponsor_list",
                    offer,
                    (found or [{}])[0],
                )
            elif match := CHAPTER.match(line):
                chapters.append(
                    {
                        "ordinal": len(chapters),
                        "label": match[1],
                        "startSeconds": seconds(match[1]),
                        "title": match[2].strip(),
                        "description": "",
                    }
                )
            elif chapters:
                chapters[-1]["description"] = (
                    chapters[-1]["description"] + " " + line
                ).strip()
    chapter_ranges(chapters, duration)
    transcript = None
    for anchor in root.select("a[href]"):
        if "transcript" in words(anchor).lower() and anchor["href"].strip() not in (
            "",
            "#",
        ):
            href = urljoin(url, anchor["href"])
            ext = PurePosixPath(urlsplit(href).path).suffix.lower().lstrip(".")
            transcript = {
                "url": href,
                "access": "public",
                "format": ext if ext in ("docx", "pdf") else "html",
                "textBasis": "PUBLISHER_TRANSCRIPT",
                "reviewNote": None,
            }
            add_links(anchor.parent, "media", "transcript")
            break
    people = [{"name": "Dave Asprey", "role": "HOST", "evidence": ["source_config"]}]
    guest = words(root.select_one('[data-id="198e4cd"] .elementor-heading-title'))
    quote = words(root.select_one('[data-id="c83ad9e"] .elementor-heading-title'))
    if guest and guest != "Dave Asprey":
        people.append(
            {
                "name": guest,
                "role": "GUEST",
                "evidence": ["publisher_quote_attribution"],
            }
        )
    episode = re.match(r"^(?:EP\s*)?(\d+)\b", title, re.IGNORECASE) or re.match(
        r"(\d+)-", post["slug"]
    )
    number = int(episode[1]) if episode else None
    image = (meta.get("og_image") or [{}])[0].get("url")
    return {
        "schemaVersion": "source-intake.work-record.v1",
        "streamId": STREAM,
        "publisherId": PUBLISHER,
        "externalId": str(post["id"]),
        "workKind": "PODCAST_EPISODE",
        "episodeNumber": number,
        "title": title,
        "canonicalUrl": url,
        "slug": post["slug"],
        "publishedAt": post["date_gmt"] + ".000Z",
        "modifiedAt": post["modified_gmt"] + ".000Z",
        "summary": summary,
        "descriptionText": "\n\n".join(notes),
        "media": {
            "audioUrl": item.get("audioUrl"),
            "audioBytes": item.get("audioBytes"),
            "durationSeconds": duration,
            "transcript": transcript,
            "coverImageUrl": image,
            "videoIds": [],
        },
        "chapters": chapters,
        "sections": sections,
        "learnings": learnings,
        "keywords": keywords,
        "links": links,
        "sponsors": sponsors,
        "people": people,
        "quotes": [{"text": quote, "speaker": guest}] if quote else [],
        "citations": [],
        "pageMeta": {
            "author": meta.get("author"),
            "ogImage": image,
            "seoTitle": meta.get("title"),
            "seoDescription": meta.get("description"),
        },
        "extraction": {"extractorVersion": VERSION, "warnings": []},
        "extensions": {
            "daveasprey": {
                "art19EpisodeId": player_id,
                "siteEpisodeNumber": number,
                "feedEpisodeNumber": int(item["episode"])
                if item.get("episode")
                else None,
                "feed": {
                    **{
                        k: item.get(k)
                        for k in ("guid", "title", "pubDate", "episodeType", "keywords")
                    },
                    "joinedBy": "art19_episode_id"
                    if player_id in feed[0]
                    else "page_link",
                }
                if item
                else None,
            }
        },
    }


def transcript_text(data, mime, url=""):
    if data.startswith(b"PK"):
        doc = ET.fromstring(ZipFile(BytesIO(data)).read("word/document.xml"))
        paragraphs = [
            "".join(el.text or "" for el in p.findall(".//{*}t"))
            for p in doc.findall(".//{*}p")
        ]
        fmt = "docx"
    elif data.startswith(b"%PDF-"):
        paragraphs = [
            page.extract_text() or "" for page in PdfReader(BytesIO(data)).pages
        ]
        fmt = "pdf"
    elif "html" in mime:
        soup = BeautifulSoup(data, "html.parser")
        main = soup.select_one(".entry-content, article, main")
        parsed = urlsplit(url)
        upload = (
            parsed.hostname == "daveasprey.com"
            and parsed.path.startswith("/wp-content/uploads/")
            and parsed.path.endswith((".html", ".htm"))
        )
        if upload and soup.body and TIMECODE.search(soup.body.get_text()):
            main = soup.body
        elif main is None or "transcript" not in soup.get_text(" ", strip=True).lower():
            raise ValueError("Linked HTML does not identify a transcript")
        paragraphs = [words(p) for p in main.select("p,li")]
        fmt = "html"
    else:
        raise ValueError("Unrecognized transcript file")
    text = "\n\n".join(clean(p) for p in paragraphs if clean(p))
    if len(text.split()) < 50:
        raise ValueError("Transcript has insufficient extractable text")
    return fmt, text


def mismatched_guest(record, text, catalog_slugs):
    tr = record["media"]["transcript"]
    name = unquote(PurePosixPath(urlsplit(tr["url"]).path).stem).lower()
    current = re.sub(r"^\d+-", "", record["slug"])
    header = clean(text.split("\n", 1)[0]).lower()
    guests = {
        person["name"].casefold()
        for person in record.get("people", [])
        if person["role"] == "GUEST"
    }
    for slug in catalog_slugs:
        suffix = re.sub(r"^\d+-", "", slug)
        if (
            suffix == current
            or suffix.replace("-", " ") in guests
            or len(suffix.split("-")) < 2
        ):
            continue
        if f"-{suffix}-" in f"-{name}-" and suffix.replace("-", " ") in header:
            return f"Publisher-linked transcript identifies {suffix.replace('-', ' ')} ({slug}); held for review."
    return None


def chunks(text, chapters):
    starts = [c["startSeconds"] for c in chapters]
    matches = list(re.finditer(r"\S+", text))
    times = [(m.start(), seconds(m[1])) for m in TIMECODE.finditer(text)]
    offsets = [p for p, _ in times]
    for i in range(0, len(matches), 350):
        group = matches[i : i + 350]
        start, end = group[0].start(), group[-1].end()
        left, right = bisect_right(offsets, start) - 1, bisect_right(offsets, end) - 1
        ts = times[max(0, left)][1] if times and (left >= 0 or right >= 0) else None
        te = times[right][1] if right >= 0 else None
        chapter = bisect_right(starts, ts) - 1 if ts is not None else -1
        part = text[start:end]
        yield {
            "chunkIndex": i // 350,
            "startOffset": start,
            "endOffset": end,
            "mediaStartSeconds": ts,
            "mediaEndSeconds": te,
            "sectionOrdinal": 0,
            "chapterOrdinal": chapter if chapter >= 0 else None,
            "speakerLabels": list(
                dict.fromkeys(
                    re.findall(
                        r"(?m)^(Speaker(?: \d+)?|[A-Z][a-z]+ [A-Z][a-z]+):", part
                    )
                )
            ),
            "tokenCount": (len(part) + 3) // 4,
            "text": part,
        }
