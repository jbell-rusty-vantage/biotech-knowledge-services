"""Build or verify the Jensen graph intake design fixture using retained primary sources."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
import sys
import unicodedata
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
TRIAL = HERE.parent
REPO = TRIAL.parents[3]
sys.dont_write_bytecode = True
sys.path.insert(0, str(TRIAL))
from inspect_trial import article_index, content

EXTRACTOR = "jats-block-text/1"
CHUNKER = "jats-paragraph-or-block/1"
NORMALIZATION = "nfc-collapse-whitespace-per-block-lf/1"
BLOCKS = {"article", "front", "body", "back", "article-meta", "title", "article-title",
          "p", "label", "caption", "fig", "sec", "ref", "table-wrap", "tr", "td", "th",
          "ack", "notes", "fn", "statement", "list-item", "abstract", "contrib", "kwd", "aff"}


def digest(data):
    return sha256(data).hexdigest()


def json_bytes(data):
    return (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def read_json(path):
    return json.loads(path.read_bytes())


def checked_bytes(path, expected):
    raw = path.read_bytes()
    if digest(raw) != expected:
        raise ValueError(f"Snapshot changed: {path.name}. Re-evaluate source-bound records.")
    return raw


def paths(root):
    """ElementTree-compatible positional selectors within a single immutable rendition."""
    result = {root: "."}
    for parent in root.iter():
        counts = Counter()
        for child in parent:
            counts[child.tag] += 1
            result[child] = f"{result[parent]}/{child.tag}[{counts[child.tag]}]"
    return result


def normalized_projection(root, selectors, snapshot, chunker=CHUNKER):
    """Walk XML once; emit each text/tail once; do not duplicate figures nested in paragraphs."""
    runs = []
    buffer = []

    def flush(block, section):
        value = " ".join(unicodedata.normalize("NFC", "".join(buffer)).split())
        if value:
            runs.append((selectors[block], section, value))
        buffer.clear()

    def visit(element, block, section):
        if element.tag == "sec":
            section = [*section, element.get("id") or selectors[element]]
        buffer.append(element.text or "")
        for child in element:
            if child.tag in BLOCKS:
                flush(block, section)
                visit(child, child, section)
                flush(child, section + ([child.get("id") or selectors[child]] if child.tag == "sec" else []))
            else:
                visit(child, block, section)
            buffer.append(child.tail or "")

    visit(root, root, [])
    flush(root, [])
    text = "\n".join(value for _, _, value in runs)
    text_hash = digest(text.encode())
    offset = 0
    segments = []
    for i, (path, section, value) in enumerate(runs):
        end = offset + len(value)
        segments.append({"index": i, "path": path, "sectionIds": section, "start": offset,
                         "end": end, "sha256": digest(value.encode())})
        offset = end + 1
    sections = [{"id": sec.get("id") or selectors[sec], "heading": content(sec.find("title")),
                 "path": selectors[sec]} for sec in root.iter("sec")]
    return text, {"snapshot": snapshot, "textSha256": text_hash, "sections": sections,
                  "textHandle": f"artifacts/{text_hash}.txt", "extractor": EXTRACTOR,
                  "normalization": NORMALIZATION, "chunker": chunker, "language": "en",
                  "coverage": "all XML element text/tail including front and back matter; excludes attributes and graphics",
                  "coordinates": "Unicode code points, zero-based, half-open",
                  "chunkIdentity": ["snapshot", "textSha256", "chunker", "index"],
                  "sizePolicy": "one contiguous normalized XML block run; no overlap or size splitting",
                  "segments": segments}


def citation_ledger(root, index, selectors, rows, snapshot):
    refs = {r["id"]: r for r in index["references"]}
    numbers = list(refs)
    all_rows = {ref_id: {"entry": ref_id, "pmid": refs[ref_id]["identifiers"]["pmid"],
                         "sourcePath": selectors[root.find(f".//ref[@id='{ref_id}']")],
                         "classification": row["route"], "screeningNote": row["note"],
                         "title": row["title"], "correctsPmids": row["corrections"],
                         "ownerDecision": "pending_owner" if row["route"] == "Candidate human intervention" else None,
                         "parentStudy": "NCT03754842", "depth": 1, "occurrences": []}
                for ref_id, row in zip(numbers, rows, strict=True)}
    for ref_id, row in zip(numbers, rows, strict=True):
        assert all_rows[ref_id]["pmid"] == row["pmid"]
    for par_no, para in enumerate(root.findall("./body//p"), 1):
        for parent in para.iter():
            for i, anchor in enumerate(parent):
                if anchor.tag != "xref" or anchor.get("ref-type") != "bibr":
                    continue
                target_ids = anchor.get("rid").split()
                links = [(target_id, "explicit", None) for target_id in target_ids]
                if len(target_ids) == 1 and (anchor.tail or "").strip() in {"–", "-", "—"} and i + 1 < len(parent):
                    end = parent[i + 1]
                    if end.tag == "xref" and end.get("ref-type") == "bibr" and end.get("rid") in refs:
                        lower, upper = numbers.index(target_ids[0]), numbers.index(end.get("rid"))
                        links.extend((target, "printed-range", selectors[end]) for target in numbers[lower + 1:upper])
                for target, basis, end_path in links:
                    source_path = selectors[anchor]
                    record = {"id": digest(json_bytes([snapshot, source_path, end_path, target])),
                              "path": source_path, "endPath": end_path, "basis": basis, "paragraph": par_no}
                    all_rows[target]["occurrences"].append(record)
    for row, expected in zip(all_rows.values(), rows, strict=True):
        counts = Counter((v["paragraph"], v["basis"]) for v in row["occurrences"])
        assert counts == Counter((v["p"], v["basis"]) for v in expected["mentions"])
    return {"schemaVersion": "trial-reference-ledger.design.1", "citingSnapshot": snapshot,
            "visitedWorkKey": "PMID within this ledger; preserve article version separately",
            "scope": "Jensen bibliography and main body, including nested figure captions",
            "entries": list(all_rows.values())}


def sources(folder, packet):
    inventory = read_json(folder / "inventory.json")
    assert inventory["study"] == "NCT03754842"
    assets = {}
    raw = {}
    for name, record in inventory["assets"].items():
        if record["status"] != "inspected":
            raise ValueError(f"Missing retained {name} capture")
        raw[name] = checked_bytes(folder / record["file"], record["sha256"])
        assets[name] = {"uri": record["url"], "capturedAt": record["retrievalStartedAt"],
                        "file": record["file"], "handleBase": "captureDirectory",
                        "sha256": record["sha256"], "bytes": len(raw[name]), "hashBasis": "RAW_BYTES",
                        "mediaType": {".xml": "application/xml", ".json": "application/json",
                                      ".pdf": "application/pdf"}[Path(record["file"]).suffix],
                        "access": "verified_local", "rights": "review per rendition before redistribution"}
    figure = packet["sources"][1]
    file = TRIAL / "proposal" / "jensen-figure-4.jpg"
    image = checked_bytes(file, figure["sha256"])
    assets["figure4"] = {"uri": figure["url"], "capturedAt": figure["retrievedAt"],
                         "file": "../proposal/jensen-figure-4.jpg", "handleBase": "fixtureDirectory",
                         "mediaType": "image/jpeg", "hashBasis": "RAW_BYTES", "bytes": len(image),
                         "sha256": figure["sha256"], "rights": figure["licence"], "access": "verified_local"}
    assets["article"]["rights"] = packet["sources"][0]["licence"]
    assets["companion"]["rights"] = "CC BY-NC-ND 4.0; retain a link and rights metadata"
    return raw, assets


def build(folder, reference_capture):
    packet = read_json(TRIAL / "proposal/jensen-packet.json")
    raw, assets = sources(folder, packet)
    article, companion = ET.fromstring(raw["article"]), ET.fromstring(raw["companion"])
    selectors, companion_paths = paths(article), paths(companion)
    index = article_index(article)
    old = (TRIAL / "proposal/evidence.js").read_text(encoding="utf8")
    assert old.startswith("const evidence = ")
    vetted = json.loads(old.removeprefix("const evidence = ").rstrip().removesuffix(";"))
    reference_sha = vetted["sourceHashes"]["pubmed"]
    assert assets["article"]["sha256"] == vetted["sourceHashes"]["article"] == packet["sources"][0]["sha256"]
    refset = ET.fromstring(checked_bytes(reference_capture, reference_sha))
    verified_refs = {r.findtext("PMID"): r for r in refset.findall(".//MedlineCitation")}
    assert len(verified_refs) == len(index["references"]) == 43
    ledger = citation_ledger(article, index, selectors, vetted["references"], assets["article"]["sha256"])
    ledger["bibliographicMetadata"] = {"file": ".scratch/trial-reading/jensen-refs.xml",
                                       "sha256": reference_sha, "basis": "EFetch PubMed records",
                                       "handleBase": "repositoryRoot"}
    for row in ledger["entries"]:
        assert row["pmid"] in verified_refs
        actual = [e.findtext("PMID") for e in verified_refs[row["pmid"]].findall(".//CommentsCorrections[@RefType='ErratumFor']")]
        assert actual == row["correctsPmids"]
    text, segmentation = normalized_projection(article, selectors, assets["article"]["sha256"])
    loc = {}

    def xml_locator(key, asset, element):
        source_root, source_paths = (article, selectors) if asset == "article" else (companion, companion_paths)
        path = source_paths[element]
        assert source_root.find(path) is element
        loc[key] = {"asset": asset, "snapshot": assets[asset]["sha256"], "kind": "jats-path",
                    "path": path, "normalizedElementHash": digest(content(element).encode())}

    for key, section_id in [("exposure", "sec9"), ("dose", "sec17"), ("chemistry", "sec10"),
                            ("function", "sec11"), ("cells", "sec12"), ("statistics", "sec34")]:
        xml_locator(key, "article", article.find(f".//sec[@id='{section_id}']/p"))
    for fig in ("F3", "F4", "F5"):
        xml_locator(fig + "-caption", "article", article.find(f".//fig[@id='{fig}']/caption"))
    xml_locator("data-availability", "companion", next(p for p in companion.iter("p") if content(p).startswith("The sequencing data (spot specific")))
    xml_locator("cohort-subset", "companion", next(p for p in companion.iter("p") if "only obtained from the placebo group" in content(p)))
    loc["F4D-region"] = {"asset": "figure4", "snapshot": assets["figure4"]["sha256"],
                         "kind": "approximate-panel", "panel": "D", "parentSize": [764, 535],
                         "bboxXYXYTopLeft": packet["locators"][1]["region"], "caption": "F4-caption"}
    registry = json.loads(raw["registry"])
    assert registry["protocolSection"]["identificationModule"]["nctId"] == packet["study"]["id"]
    primary = registry["protocolSection"]["outcomesModule"]["primaryOutcomes"][0]
    loc["registry-primary"] = {"asset": "registry", "snapshot": assets["registry"]["sha256"],
                              "kind": "json-pointer", "path": "/protocolSection/outcomesModule/primaryOutcomes/0",
                              "value": primary}
    assert "immunohistochemistry" in primary["description"]
    registry_arms = registry["protocolSection"]["armsInterventionsModule"]["armGroups"]
    result_specs = [
        ("blood-nad", "whole blood NAD+", "between arms", "increased with NRPT", "3A", "chemistry", "F3-caption", [16, 15]),
        ("muscle-nad", "bulk skeletal muscle NAD+", "between arms", "no supplementation effect detected", "3B", "chemistry", "F3-caption", [16, 14]),
        ("muscle-injury", "bulk skeletal muscle NAD+", "change after injury over time", "increased after injury", "3B", "chemistry", "F3-caption", [16, 14]),
        ("strength", "knee-extension MVC and rate of force development", "between arms", "no supplementation effect detected", "4D", "function", "F4-caption", [16, 15]),
        ("stem-cells", "absolute muscle stem cells per mg of muscle tissue", "between arms at day 8 after injury", "no detected difference", "5B", "cells", "F5-caption", [16, 15]),
    ]
    results = [{"id": key, "measure": measure, "contrast": contrast, "authorsFinding": finding,
                "figurePanel": panel, "locatorIds": [paragraph, caption], "figureCaptionGroupN": {"nrpt": n[0], "placebo": n[1]},
                "estimate": None, "interval": None, "analysis": "author report, qualitative here",
                "sourceFamily": "PMID35998039", "cohort": "NCT03754842.randomized"}
               for key, measure, contrast, finding, panel, paragraph, caption, n in result_specs]
    results[3]["locatorIds"].append("F4D-region")
    results[4]["pValueText"] = "P = 0.58"
    assert results[4]["pValueText"] in content(article.find(loc["cells"]["path"]))
    data = [
        ("DREAMapp", "study-generated spot-specific gene-count matrix", "https://dreamapp.biomed.au.dk/HuMdb/", "reference_only"),
        ("GSE167186", "reused single-nucleus data", "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE167186", "reference_only"),
        ("GSE143704", "reused single-nucleus data", "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE143704", "reference_only"),
        ("EGAS00001005599", "reused single-cell data", "https://ega-archive.org/studies/EGAS00001005599", "reference_only"),
        ("participant-data", "deidentified data subject to author conditions and transfer agreement", None, "on_request"),
    ]
    contracts = {"schemaVersion": "trial-intake.graph-design.1", "mode": "design_fixture", "ownerDecision": "pending_owner",
                 "release": vetted["pin"], "study": packet["study"], "articleIds": index["ids"],
                 "assets": assets, "locators": loc, "segmentsManifest": "segments.json",
                 "referenceLedger": "references.json", "arms": packet["arms"], "registeredArmDescriptions": registry_arms,
                 "productMatch": {"name": "Basis", "supplierNamedInPaper": "Elysium Health",
                                  "match": "study product named", "dose": "500 mg NR and 100 mg PT twice daily",
                                  "locatorId": "dose", "currentRetailEditionMatch": "unresolved"},
                 "results": results, "registeredPrimary": primary, "reportedPrimaryLocator": "statistics",
                 "reviewHolds": ["earliest registry history and original protocol/SAP pending",
                                 "difference in definition and time between registered and published primary outcome",
                                 "no sustained time-to-strength-recovery estimate or interval extracted",
                                 "visit-specific denominators, all estimates and numerical intervals incomplete"],
                 "assetsInArticle": {"figures": [f["id"] for f in index["figures"]],
                                     "tables": [t["id"] for t in index["tables"]],
                                     "figureBytesVerified": ["F4"], "otherFigures": "captions indexed; image handles pending"},
                 "datasets": [{"id": k, "role": role, "uri": uri, "access": access, "ownerReport": "PMC12141666",
                               "locatorId": "data-availability", "cohortLocator": "cohort-subset" if k == "DREAMapp" else None,
                               "filesVerified": 0, "version": None, "license": None} for k,role,uri,access in data],
                 "promotion": {"state": "design_only", "executorPlan": None, "admissionWitness": None,
                               "applyReceipt": None, "verifiedGraphEffects": None}}
    return contracts, ledger, segmentation, text


def verify_local(fixture, ledger, segments, text):
    assert fixture["release"] == read_json(REPO / "schema/pinned/PIN.json")["schemaReleaseDigest"]
    assert len({r["pmid"] for r in ledger["entries"]}) == 43
    ids = [v["id"] for r in ledger["entries"] for v in r["occurrences"]]
    assert len(ids) == len(set(ids))
    assert [r["entry"] for r in ledger["entries"] if r["correctsPmids"]] == ["B2", "B37"]
    for segment in segments["segments"]:
        value = text[segment["start"]:segment["end"]]
        assert digest(value.encode()) == segment["sha256"]
    result = next(r for r in fixture["results"] if r["id"] == "strength")
    assert result["contrast"] == "between arms" and result["figurePanel"] == "4D"
    for row in fixture["results"]:
        assert all(key in fixture["locators"] for key in row["locatorIds"])
    assert fixture["productMatch"]["currentRetailEditionMatch"] == "unresolved"
    return {"mode": "offline fixture verification", "verifiedRawAssets": len(fixture["assets"]),
            "verifiedBibliographyMetadataSnapshots": 1, "verifiedTextGenerations": 1,
            "articleSectionsWithJatsIds": len({s for row in segments["segments"] for s in row["sectionIds"]}),
            "verifiedChunkSpans": len(segments["segments"]), "referenceEntries": len(ledger["entries"]),
            "referenceOccurrencesIncludingRanges": len(ids), "completedGraphWrites": 0}


def rehearse_staging(fixture, ledger):
    """Exercise the proposed handoff in memory without invoking a BKS write capability."""
    with sqlite3.connect(":memory:") as db:
        db.executescript("""
            CREATE TABLE work (study TEXT PRIMARY KEY, product TEXT, edition_match TEXT);
            CREATE TABLE finding (id TEXT PRIMARY KEY, study TEXT, panel TEXT, contrast TEXT);
            CREATE TABLE witness (id TEXT PRIMARY KEY, asset TEXT, locator TEXT);
            CREATE TABLE supported_by (finding TEXT, witness TEXT, PRIMARY KEY(finding,witness));
            CREATE TABLE citation (id TEXT PRIMARY KEY, target TEXT, selector TEXT);
        """)
        tables = ("work", "finding", "witness", "supported_by", "citation")

        def stage():
            study = fixture["study"]["id"]
            match = fixture["productMatch"]
            db.execute("INSERT OR IGNORE INTO work VALUES(?,?,?)", (study, match["name"], match["currentRetailEditionMatch"]))
            for result in fixture["results"]:
                db.execute("INSERT OR IGNORE INTO finding VALUES(?,?,?,?)", (result["id"], study, result["figurePanel"], result["contrast"]))
                for key in result["locatorIds"]:
                    loc = fixture["locators"][key]
                    db.execute("INSERT OR IGNORE INTO witness VALUES(?,?,?)", (key, loc["snapshot"], loc.get("path", loc.get("panel"))))
                    db.execute("INSERT OR IGNORE INTO supported_by VALUES(?,?)", (result["id"], key))
            for row in ledger["entries"]:
                db.executemany("INSERT OR IGNORE INTO citation VALUES(?,?,?)",
                               [(occ["id"], row["pmid"], occ["path"]) for occ in row["occurrences"]])
            return {table: db.execute(f"SELECT count(*) FROM {table}").fetchone()[0] for table in tables}

        first = stage()
        assert stage() == first
        product_query = """SELECT study, panel, locator, edition_match FROM work JOIN finding USING(study)
            JOIN supported_by ON finding.id=supported_by.finding JOIN witness ON witness.id=supported_by.witness
            WHERE product=? AND finding.id=? AND witness.id=?"""
        product = db.execute(product_query, ("Basis", "muscle-nad", "chemistry")).fetchall()
        assert product == [(fixture["study"]["id"], "3B", fixture["locators"]["chemistry"]["path"], "unresolved")]
        source_query = """SELECT product, panel, contrast FROM witness JOIN supported_by ON witness.id=supported_by.witness
            JOIN finding ON finding.id=supported_by.finding JOIN work USING(study) WHERE asset=? AND locator=? ORDER BY panel, contrast"""
        source = db.execute(source_query, (fixture["assets"]["figure4"]["sha256"], "D")).fetchall()
        assert source == [("Basis", "4D", "between arms")]
        return {"stage": first, "identicalReplayDelta": 0,
                "productFirst": {"study": product[0][0], "panel": product[0][1], "path": product[0][2], "retailEdition": product[0][3]},
                "sourceFirst": {"studyProduct": source[0][0], "panel": source[0][1], "contrast": source[0][2]}}


def rehearse_versions(raw, artifact):
    root = ET.fromstring(raw)
    snapshot = digest(raw)
    text, original = normalized_projection(root, paths(root), snapshot)
    # A benign metadata-only change still creates a different captured rendition.
    changed = ET.fromstring(raw + b"\n")
    revised_text, revised = normalized_projection(changed, paths(changed), digest(raw + b"\n"))
    assert revised["snapshot"] != snapshot and revised_text == text
    # A different extraction changes coordinates even when source bytes are identical.
    alternate = digest(text.replace("\n", "\r\n").encode())
    assert alternate != original["textSha256"]
    # Rehearse a new grouping of the same text. Disallow joining across a section boundary.
    spans = []
    for item in original["segments"]:
        if spans and spans[-1]["sectionIds"] == item["sectionIds"] and spans[-1]["count"] == 1:
            spans[-1].update(end=item["end"], count=2)
        else:
            spans.append({"start": item["start"], "end": item["end"], "sectionIds": item["sectionIds"], "count": 1})
    assert len(spans) < len(original["segments"])
    def generation(snapshot_key, text_key, segmentation_key, model_key):
        return digest(json_bytes([snapshot_key, text_key, segmentation_key, model_key]))
    current = generation(snapshot, original["textSha256"], CHUNKER, "model-A")
    changed_model = generation(snapshot, original["textSha256"], CHUNKER, "model-B")
    assert current != changed_model and artifact == text
    return {"changedSource": "distinct snapshot; same normalized text; new locator identity required",
            "changedExtraction": "synthetic CRLF alternative has a different text digest and coordinate basis",
            "changedSegmentation": {"firstSpanCount": len(original["segments"]), "alternateSpanCount": len(spans)},
            "changedModel": "distinct simulated index generations; source and chunk identities preserved",
            "embeddingProviderCalls": 0, "originalTextReopenedAfterVariants": True}


def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization so fixture integrity assertions execute.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture", type=Path, default=REPO / ".scratch/trial-inspection/NCT03754842-c3uji6kn")
    parser.add_argument("--reference-capture", type=Path, default=REPO / ".scratch/trial-reading/jensen-refs.xml")
    parser.add_argument("--write", action="store_true", help="rebuild fixture manifests and ignored text artifact")
    args = parser.parse_args()
    fixture, ledger, segments, text = build(args.capture, args.reference_capture)
    prior_path = HERE / "jensen.json"
    if prior_path.exists():
        previous = read_json(prior_path)["assets"]
        reviewed = {k: value["sha256"] for k, value in previous.items()}
        observed = {k: value["sha256"] for k, value in fixture["assets"].items()}
        if observed != reviewed:
            raise ValueError("Retained inputs differ from the reviewed fixture. Create a new fixture revision.")
    summary = verify_local(fixture, ledger, segments, text)
    outputs = {"jensen.json": json_bytes(fixture), "references.json": json_bytes(ledger),
               "segments.json": json_bytes(segments), segments["textHandle"]: text.encode()}
    for name, value in outputs.items():
        path = HERE / name
        if args.write:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(value)
        checked_bytes(path, digest(value))
    summary["stagingReadback"] = rehearse_staging(fixture, ledger)
    original = (HERE / segments["textHandle"]).read_bytes().decode("utf8")
    summary["versionChecks"] = rehearse_versions(checked_bytes(args.capture / "article.xml", fixture["assets"]["article"]["sha256"]), original)
    verification = HERE / "verification.json"
    if args.write:
        verification.write_bytes(json_bytes(summary))
    checked_bytes(verification, digest(json_bytes(summary)))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
