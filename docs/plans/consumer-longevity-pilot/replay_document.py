"""Replay the DXR04 public-document retrieval fixture from BKS, without a network call."""

import csv
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import unicodedata
from pathlib import Path

import pymupdf


BKS = Path(__file__).resolve().parents[3]
RUN = BKS / ".scratch/consumer-longevity-pilot/DXR04"
ATLAS = BKS.parent / "docs/consumer-evidence-atlas/report-gallery.csv"
CHUNKER = "newline-window-1200-codepoints/v1"
QUOTE = "Consider supplements like ALA, berberine, or dihydroberberine"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def chunks(text):
    start = 0
    while start < len(text):
        end = min(start + 1200, len(text))
        if end < len(text):
            boundary = text.rfind("\n", start + 600, end)
            if boundary < 0:
                boundary = text.rfind(" ", start + 600, end)
            if boundary >= 0:
                end = boundary + 1
        yield start, end, text[start:end]
        start = end


def check_knowledge_capture(text_path, version, public_url, row_quote):
    cli = BKS.parents[1] / "platform/agent-knowledge-services/apps/verification-executor/dist/index.js"
    env = {k: v for k, v in os.environ.items() if not k.startswith(("VERIFY_", "KNOWLEDGE_", "KS_"))}
    env["VERIFY_STORE_DIR"] = str(RUN / "ks-verification" / version)
    def invoke(args, expected):
        proc = subprocess.run(["node", str(cli), *args, "--run", "dxr04-projection"],
                              env=env, capture_output=True, encoding="utf-8", timeout=30)
        if proc.returncode != expected:
            raise ValueError(f"Knowledge verification {args[0]} returned {proc.returncode}: {proc.stderr[:250]}")
        return json.loads(proc.stdout)
    capture_id = "dxr04-firecrawl-text"
    captured = invoke(["capture-file", str(text_path), "--capture-id", capture_id,
                       "--source-uri", public_url, "--media-type", "text/markdown"], 0)
    checks = []
    for label, quote, expected, code in [
        ("recommendation alone", QUOTE, "ambiguous", 1),
        ("recommendation with HbA1c row", row_quote, "resolved", 0),
        ("invented efficacy statement", "Berberine doubled lifespan in this TruAge trial.", "not_found", 1),
    ]:
        result = invoke(["locate", capture_id, quote], code)
        if result["status"] != expected:
            raise ValueError(f"Unexpected locator status for {label}")
        checks.append(dict(case=label, status=result["status"], occurrences=result["occurrenceCount"],
                           selectedDigest=result.get("selectedContentDigest")))
    return {"surface": "knowledge-verify capture-file and locate, local store",
            "capturedRepresentation": "normalized Firecrawl Markdown", "captureId": captured["captureId"],
            "checks": checks}


def main():
    with ATLAS.open(encoding="utf-8-sig", newline="") as file:
        row = next(row for row in csv.DictReader(file) if row["Report ID"] == "DXR04")
    source_path = RUN / "source.pdf"
    source_hash = digest(source_path.read_bytes())
    if source_hash != row["SHA-256"]:
        raise ValueError("PDF differs from the indexed public snapshot")

    raw = (RUN / ".firecrawl/report.md").read_bytes()
    text = unicodedata.normalize("NFC", raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n"))
    version = digest(text.encode())
    text_path = RUN / f"{version}.md"
    text_path.write_bytes(text.encode())
    parts = list(chunks(text))
    with (RUN / f"{version}-chunks.jsonl").open("w", encoding="utf-8", newline="\n") as file:
        for index, (start, end, body) in enumerate(parts):
            file.write(json.dumps(dict(chunkIndex=index, startOffset=start, endOffset=end, text=body,
                                       chunkerVersion=CHUNKER, snapshotHash=source_hash, textVersionHash=version)) + "\n")
    if "".join(body for _, _, body in parts) != text:
        raise ValueError("Chunk reconstruction failed")
    offsets = [match.start() for match in re.finditer(re.escape(QUOTE), text)]
    row_match = re.search(r"<tr>[^<]*<td[^>]*>Function HbA1c:(?:(?!</tr>).)*?" + re.escape(QUOTE), text, re.S)
    if row_match is None:
        raise ValueError("The HbA1c table row no longer contains the fixture passage")
    row_offset = row_match.end() - len(QUOTE)
    witnesses = [i for i, (start, end, _) in enumerate(parts)
                 if start <= row_offset and row_offset + len(QUOTE) <= end]
    with sqlite3.connect(":memory:") as db:
        db.execute("CREATE VIRTUAL TABLE passages USING fts5(body)")
        db.executemany("INSERT INTO passages(rowid, body) VALUES (?, ?)", enumerate(body for _, _, body in parts))
        query = "HbA1c AND dihydroberberine"
        ranked = [r[0] for r in db.execute(
            "SELECT rowid FROM passages WHERE passages MATCH ? ORDER BY rank, rowid LIMIT 5", (query,))]
    with pymupdf.open(source_path) as pdf:
        page_text = [re.sub(r"\s+", " ", page.get_text()) for page in pdf]
        quote_pages = [i for i, body in enumerate(page_text, 1) if QUOTE in body]
        pages = [i for i in quote_pages if re.search(r"HbA1c: Glycated hemoglobin.{0,400}?"
                 + re.escape(QUOTE), page_text[i - 1])]
        page_count = len(pdf)
    hit = next((i for i in ranked if i in witnesses), None)
    if pages != [16] or hit is None or page_count != int(row["PDF pages verified locally"]):
        raise ValueError(f"Document witness failed: pages={pages}, retrieved={ranked}, witnesses={witnesses}")
    ks = check_knowledge_capture(text_path, version, row["Official sample URL"], row_match.group())
    proof = {
        "case": "DXR04", "scope": "Local text retrieval and independent PDF page check",
        "source": row["Official sample URL"], "sourceSha256": source_hash, "pages": page_count,
        "extractor": "Firecrawl parse (captured with CLI 1.23.1, backend build unreported)",
        "rawExtractionSha256": digest(raw), "normalization": "UTF-8, strip initial BOM, LF, NFC; Unicode code point offsets",
        "textVersionHash": version, "chunkerVersion": CHUNKER, "chunkCount": len(parts),
        "retrieval": {"engine": "SQLite FTS5", "query": query, "rankedChunkIndices": ranked,
                      "matchingChunkIndices": sorted(witnesses), "rank": ranked.index(hit) + 1},
        "locatorWitness": {"pageOneBased": pages[0], "quote": QUOTE, "quoteSha256": digest(QUOTE.encode()),
                           "startOffset": row_offset, "endOffset": row_offset + len(QUOTE), "allExtractedQuoteOffsets": offsets,
                           "offsetBasis": "normalized Firecrawl text", "quoteOnlyPages": quote_pages,
                           "disambiguation": "HbA1c table row in extraction and corresponding HbA1c block in PDF",
                           "pageVerifiedWith": f"PyMuPDF {pymupdf.VersionBind}, whitespace folded for page matching"},
        "summary": {"author": "Codex harness", "kind": "passage", "text": "The vendor lists berberine among the options in its HbA1c recommendations.",
                    "sourceChunkIndex": hit, "sourcePage": pages[0],
                    "candidateMentions": ["HbA1c", "berberine"], "attributedTo": row["Company"]},
        "judgmentFixture": {"scope": "The sample lists the recommendation", "expectedEvidenceRole": "SUPPORTS",
                            "originOfSource": "vendor sample", "clinicalBenefit": "insufficient evidence from this document"},
        "knowledgeVerification": ks,
        "graphState": "staged example; identity resolution, graph projection and adjudication readback pending",
    }
    print(json.dumps(proof, indent=2))


if __name__ == "__main__":
    main()
