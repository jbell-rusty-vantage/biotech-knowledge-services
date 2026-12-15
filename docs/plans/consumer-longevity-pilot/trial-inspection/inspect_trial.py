"""Capture and inspect the public records for one of the two NRPT reading sessions."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from zipfile import BadZipFile, ZipFile

HERE = Path(__file__).resolve().parent
DEFAULT_STORE = HERE.parents[3] / ".scratch" / "trial-inspection"
HREF = "{http://www.w3.org/1999/xlink}href"
WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def content(node):
    return " ".join("".join(node.itertext()).split()) if node is not None else ""


def word_paragraph(p):
    # Field instructions also contain text in Word XML. The visible runs use w:t.
    return "".join(n.text or "" for n in p.iter(WORD + "t")).strip()


def citation_mentions(root, references):
    order = {r["id"]: i for i, r in enumerate(references) if r["id"]}
    mentions = []
    for number, paragraph in enumerate(root.findall("./body//p"), start=1):
        for parent in paragraph.iter():
            children = list(parent)
            for i, x in enumerate(children):
                if x.tag != "xref" or x.get("ref-type") != "bibr":
                    continue
                targets = x.get("rid", "").split()
                mentions.append({"targets": targets, "paragraph": number})
                if len(targets) != 1 or (x.tail or "").strip() not in {"–", "-", "—"} or i + 1 >= len(children):
                    continue
                end = children[i + 1]
                if end.tag == "xref" and end.get("ref-type") == "bibr":
                    start_idx, end_idx = order.get(targets[0]), order.get(end.get("rid"))
                    if start_idx is not None and end_idx is not None and start_idx + 1 < end_idx:
                        mentions.append({"targets": [r["id"] for r in references[start_idx + 1:end_idx]],
                                         "paragraph": number, "basis": "printed-range"})
    return mentions


def article_index(root):
    def entries(tag):
        return [{"id": n.get("id"), "label": content(n.find("label")),
                 "title": content(n.find("title")), "caption": content(n.find("caption"))}
                for n in root.iter(tag)]

    attachments = {}
    for item in root.iter("supplementary-material"):
        for link in item.iter("media"):
            if link.get(HREF):
                attachments.setdefault(link.get(HREF), []).append(item.get("id"))

    references = []
    for ref in root.iter("ref"):
        identifiers = {n.get("pub-id-type"): content(n) for n in ref.iter("pub-id")}
        for link in ref.iter("ext-link"):
            scheme = link.get("ext-link-type")
            if scheme in {"doi", "pmid", "pmcid"} and link.get(HREF):
                identifiers.setdefault(scheme, link.get(HREF))
        references.append({"id": ref.get("id"), "title": content(ref.find(".//article-title")),
                           "citation": content(ref.find(".//mixed-citation")) or content(ref.find(".//element-citation")),
                           "identifiers": identifiers})

    return {
        "ids": {x.get("pub-id-type"): x.text for x in root.findall(".//article-meta/article-id")},
        "authors": [content(x.find("given-names")) + " " + content(x.find("surname"))
                    for x in root.findall(".//article-meta/contrib-group/contrib/name")],
        "sections": entries("sec"), "figures": entries("fig"), "tables": entries("table-wrap"),
        "attachments": attachments,
        "references": references,
        "citationMentions": citation_mentions(root, references),
    }


def inspect_asset(key, raw, trial, profile):
    if key == "registry":
        record = json.loads(raw)
        protocol = record["protocolSection"]
        if protocol["identificationModule"]["nctId"] != trial:
            raise ValueError("registry identity mismatch")
        return {k: protocol.get(k) for k in ("identificationModule", "statusModule", "designModule",
                "armsInterventionsModule", "outcomesModule", "referencesModule")} | {
                "hasResults": record["hasResults"], "documentSection": record.get("documentSection")}
    if key == "pubmed":
        root = ET.fromstring(raw)
        if root.findtext(".//MedlineCitation/PMID") != profile["pmid"]:
            raise ValueError("PubMed identity mismatch")
        return {"title": content(root.find(".//ArticleTitle")),
                "relatedRecords": [dict(relation=x.get("RefType"), pmid=x.findtext("PMID"))
                                   for x in root.iter("CommentsCorrections")]}
    if key in {"article", "correction", "companion"}:
        root = ET.fromstring(raw)
        if root.tag != "article":
            raise ValueError("expected a JATS article")
        index = article_index(root)
        if key == "article" and index["ids"].get("pmid") != profile["pmid"]:
            raise ValueError("article identity mismatch")
        return index
    if re.fullmatch(r"table[1-7]", key):
        with ZipFile(io.BytesIO(raw)) as doc:
            body = ET.fromstring(doc.read("word/document.xml")).find(WORD + "body")
        return {"tables": [[[" ".join(word_paragraph(p) for p in cell.iter(WORD + "p")).strip()
                              for cell in row.findall(WORD + "tc")]
                             for row in table.findall(WORD + "tr")] for table in body.iter(WORD + "tbl")],
                "surroundingParagraphs": [s for p in body.findall(WORD + "p") if (s := word_paragraph(p))]}
    if key in {"supplement", "disclosures"} and raw.startswith(b"%PDF-"):
        return {"mediaType": "application/pdf", "review": "open original PDF for page-level evidence"}
    raise ValueError("unexpected asset type")


def run(trial, profile, store):
    store.mkdir(parents=True, exist_ok=True)
    # A new observation keeps prior versions and partial captures available for comparison.
    folder = Path(tempfile.mkdtemp(prefix=trial + "-", dir=store))
    manifest = {"study": trial, "assets": {}}
    for key, url in profile["assets"].items():
        stamp = datetime.now(timezone.utc).isoformat()
        record = {"url": url, "retrievalStartedAt": stamp}
        manifest["assets"][key] = record
        try:
            suffix = ".docx" if key.startswith("table") else {
                "registry": ".json", "supplement": ".pdf", "disclosures": ".pdf"
            }.get(key, ".xml")
            path = folder / (key + suffix)
            response = subprocess.run(["curl", "--fail", "--silent", "--show-error", "--location",
                "--max-time", "40", "--output", str(path), "--write-out", "%{url_effective}", url],
                capture_output=True, text=True, check=True)
            raw = path.read_bytes()
            record.update(resolvedUrl=response.stdout, file=path.name, sha256=sha256(raw).hexdigest())
            record["inspection"] = inspect_asset(key, raw, trial, profile)
            record["status"] = "inspected"
        except (OSError, ValueError, ET.ParseError, KeyError, subprocess.CalledProcessError,
                BadZipFile) as exc:
            record.update(status="hold", reason=getattr(exc, "stderr", "") or str(exc))
        temp = folder / "inventory.tmp"
        temp.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        temp.replace(folder / "inventory.json")
        print(key, record["status"], flush=True)
    print(folder / "inventory.json")
    return int(any(a["status"] == "hold" for a in manifest["assets"].values()))


if __name__ == "__main__":
    profiles = json.loads((HERE / "sources.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trial", choices=profiles)
    parser.add_argument("--store", type=Path, default=DEFAULT_STORE)
    args = parser.parse_args()
    raise SystemExit(run(args.trial, profiles[args.trial], args.store))
