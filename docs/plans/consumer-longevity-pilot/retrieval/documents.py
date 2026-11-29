"""Rebuild the document inventory, page/row witnesses, KS capture-file/locate checks and paired retrieval traces."""

import hashlib
import json
import os
import re
import sqlite3
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from replay_document import chunks
from evidence import BKS, KS, PILOT, QUOTE, sha

RUN = PILOT / "document-verification"
CLI = KS / "apps/verification-executor/dist/index.js"
DOCS = {
    "DXR04": (
        "TruDiagnostic Advanced TruAge Xtra public sample",
        "illustrative vendor report",
        "TruDiagnostic",
    ),
    "FITZ": (
        "Fitzgerald et al., Aging 15 (2023), DOI 10.18632/aging.204602",
        "peer-reviewed uncontrolled case series",
        "Fitzgerald et al.",
    ),
    "WEST": (
        "Westerman et al., Scientific Reports 8 (2018), DOI 10.1038/s41598-018-33008-7",
        "peer-reviewed observational cohort",
        "Westerman et al.",
    ),
    "TRUCASE": ("When Standard Labs Miss Disease", "vendor clinical vignette", "TruDiagnostic"),
}
# Fixed summary passages selected by the Codex reviewer. Captures, chunk offsets and KS results are recomputed.
# Stored short selectors are excerpt anchors; local verification additionally binds the complete page or source row.
GOLD = [
    (
        "Q1",
        "DXR04",
        16,
        "HbA1c recommendation",
        "HbA1c glycated hemoglobin berberine",
        "HbA1c and dihydroberberine recommendations",
        None,
        "TruDiagnostic lists berberine among the options in the HbA1c row of its sample report.",
        "SUPPORTS",
    ),
    (
        "Q2",
        "FITZ",
        1,
        "Abstract",
        "Horvath DNAmAge lifestyle series",
        "mean decrease after eight weeks of lifestyle change",
        "average decrease of 4.60 years",
        "In a series of six women the authors reported a mean decrease of 4.60 years in Horvath DNAmAge over eight weeks.",
        "SUPPORTS",
    ),
    (
        "Q3",
        "FITZ",
        3,
        "Table 1, participant 5",
        "Horvath DNAmAge participant 5",
        "participant 5 baseline endpoint unchanged",
        "5 62 60.30 60.30 0",
        "Table 1 records an unchanged clock estimate of 60.30 for participant 5.",
        "QUALIFIES",
    ),
    (
        "Q4",
        "FITZ",
        4,
        "Conclusions, limitations",
        "case series control group Horvath",
        "does the case series identify a control group",
        "lack of a control group",
        "The authors identify the absence of a control group as a limitation.",
        "QUALIFIES",
    ),
    (
        "Q5",
        "FITZ",
        6,
        "Laboratory testing and DNAmAge analysis",
        "TruDiagnostic laboratory Horvath DNAmAge",
        "which lab did the baseline and week 8 testing",
        "week 8 for all six participants by TruDiagnostc Laboratory",
        "The authors identify the laboratory for the paired measurements as TruDiagnostic.",
        "SUPPORTS",
    ),
    (
        "Q6",
        "WEST",
        1,
        "Abstract",
        "InsideTracker generally healthy biomarker cohort",
        "how many generally healthy people supplied biomarker results",
        "1032 generally healthy individuals",
        "Westerman and colleagues analyzed longitudinal blood biomarkers in 1,032 generally healthy platform users.",
        "SUPPORTS",
    ),
    (
        "Q7",
        "WEST",
        4,
        "Results, selected interventions",
        "InsideTracker adherence intervention",
        "was adherence rigorously measured",
        "lack rigorous measures of adherence",
        "The investigators identified limited adherence measurement as a constraint on interpretation.",
        "QUALIFIES",
    ),
    (
        "Q8",
        "WEST",
        6,
        "Discussion, baseline selection",
        "InsideTracker regression to mean biomarker",
        "selection on baseline values regression to the mean",
        "statistical regression to the mean",
        "The investigators identified regression to the mean as one explanation for the observed changes.",
        "QUALIFIES",
    ),
    (
        "Q9",
        "TRUCASE",
        None,
        "Clinical Action, Coronary CT angiogram",
        "TruDiagnostic clinical action coronary CT angiogram",
        "what confirmed plaque in the vendor case",
        "Mixed calcified & non-calcified coronary plaques identified.",
        "TruDiagnostic attributes the coronary plaque finding in this vignette to a CT angiogram.",
        "SUPPORTS",
    ),
]


def normalized(t):
    return " ".join(unicodedata.normalize("NFC", t).split())


def check_case_series_discrepancy():
    with pymupdf.open(PILOT / "public/tru-series-pdf/source.bin") as doc:
        narrative = normalized(doc[1].get_text())
        table = normalized(doc[2].get_text())
    assert "mbaseline = 51.23" in narrative and "mendpoint = 55.83" in narrative
    rows = re.findall(
        r"\b([1-6]) [0-9]{2} ([0-9]{2}\.[0-9]{2}) ([0-9]{2}\.[0-9]{2}) (?:-[0-9]+\.[0-9]{2}|0)\b", table
    )
    assert [idx for idx, _, _ in rows] == list("123456")
    means = [round(sum(float(r[col]) for r in rows) / len(rows), 2) for col in (1, 2)]
    assert means == [55.83, 51.23]
    return dict(
        document="FITZ",
        narrativePage=2,
        narrativeBaseline=51.23,
        narrativeEndpoint=55.83,
        tablePage=3,
        tableRows=6,
        recomputedBaseline=means[0],
        recomputedEndpoint=means[1],
        meanChange=round(means[1] - means[0], 2),
        findings="Page 2 reverses the group means. The participant table supports the direction and magnitude in the abstract.",
    )


def get_docs():
    inventory = {}
    passages = []
    for name, (title, kind, author) in DOCS.items():
        page_offsets = {}
        if name == "DXR04":
            proof = json.loads((HERE.parent / "document-proof.json").read_text())
            source = (PILOT / "DXR04/source.pdf").read_bytes()
            doc = pymupdf.open(stream=source)
            text = (PILOT / "DXR04" / (proof["textVersionHash"] + ".md")).read_bytes().decode()
            sections = [(None, text)]
            parser = proof["extractor"]
            url = proof["source"]
            page_count = len(doc)
            coordinates = proof["normalization"]
            source_hash = proof["sourceSha256"]
        else:
            dirname = {"FITZ": "tru-series-pdf", "WEST": "inside-study-pdf", "TRUCASE": "trucase"}[name]
            folder = PILOT / "public" / dirname
            m = json.loads((folder / "manifest.json").read_text())
            source = (folder / "source.bin").read_bytes()
            url = m["url"]
            source_hash = m["sourceSha256"]
            if name == "TRUCASE":
                text = (folder / "text.txt").read_bytes().decode()
                assert sha(text.encode()) == m["textSha256"]
                sections = [(None, text)]
                page_count = None
                parser = m["parser"]
                coordinates = "HTML text; Unicode code points"
            else:
                doc = pymupdf.open(stream=source)
                sections = [(p.number + 1, normalized(p.get_text())) for p in doc]
                text = "\n".join(t for _, t in sections)
                page_count = len(doc)
                parser = "PyMuPDF " + pymupdf.VersionBind + " NFC folded whitespace, LF page separator"
                coordinates = "Unicode code points in normalized page-joined text"
        assert sha(source) == source_hash
        version = sha(text.encode())
        dst = RUN / name
        dst.mkdir(parents=True, exist_ok=True)
        (dst / "text.txt").write_bytes(text.encode())
        offset = 0
        index = 0
        for page, section in sections:
            page_offsets[page] = (offset, offset + len(section))
            for start, end, part in chunks(section):
                passages.append(
                    dict(
                        doc=name,
                        id=f"{name}-{index}",
                        page=page,
                        start=offset + start,
                        end=offset + end,
                        text=part,
                        digest=sha(part.encode()),
                        entity="",
                        summary="",
                    )
                )
                index += 1
            offset += len(section) + 1
        inventory[name] = dict(
            title=title,
            kind=kind,
            author=author,
            url=url,
            sourceSha256=source_hash,
            bytes=len(source),
            pages=page_count,
            textSha256=version,
            parser=parser,
            coordinates=coordinates,
            chunks=index,
            chunker="newline-window-1200-codepoints/v1",
            chunkScope="per native page" if name in {"FITZ", "WEST"} else "entire normalized rendition",
            pageOffsets=page_offsets,
        )
    return inventory, passages


def ks(doc, *args, expected=0):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("KS_", "VERIFY_", "KNOWLEDGE_"))}
    env["VERIFY_STORE_DIR"] = str(RUN / doc / "ks")
    proc = subprocess.run(
        ["node", str(CLI), *args, "--run", "public-docs-eval"],
        env=env,
        capture_output=True,
        encoding="utf8",
        timeout=35,
    )
    if proc.returncode != expected:
        raise ValueError(str(proc.stdout + proc.stderr)[:280])
    return json.loads(proc.stdout)


def main():
    RUN.mkdir(parents=True, exist_ok=True)
    docs, parts = get_docs()
    for key, item in docs.items():
        result = ks(
            key,
            "capture-file",
            str(RUN / key / "text.txt"),
            "--capture-id",
            key.lower() + "-text-" + item["textSha256"][:12],
            "--source-uri",
            item["url"],
            "--media-type",
            "text/plain",
        )
        item["ksCaptureId"] = result["captureId"]
    traces = []
    for case, doc, page, row, entities, query, selector, summary, role in GOLD:
        text = (RUN / doc / "text.txt").read_bytes().decode()
        if doc == "DXR04":
            selector = re.search(r"Function HbA1c:(?:(?!</tr>).)*?" + re.escape(QUOTE), text, re.S)[0]
        assert text.count(selector) == 1, (case, selector)
        begin = text.index(selector)
        end = begin + len(selector)
        started = time.perf_counter()
        ks_result = ks(doc, "locate", docs[doc]["ksCaptureId"], selector)
        verify_ms = round((time.perf_counter() - started) * 1000, 2)
        assert ks_result["status"] == "resolved" and ks_result["occurrenceCount"] == 1, (case, ks_result)
        part = next(p for p in parts if p["doc"] == doc and p["start"] <= begin and end <= p["end"])
        assert page is None or part["page"] == page or doc == "DXR04"
        if doc == "DXR04":
            with pymupdf.open(PILOT / "DXR04/source.pdf") as pdf:
                row_pattern = r"HbA1c: Glycated hemoglobin.{0,400}?" + re.escape(QUOTE)
                assert [p.number + 1 for p in pdf if re.search(row_pattern, normalized(p.get_text()))] == [
                    page
                ]
        part["entity"] += " " + entities
        part["summary"] += " " + summary
        traces.append(
            dict(
                case=case,
                doc=doc,
                page=page,
                row=row,
                query=query,
                summary=summary,
                role=role,
                entityMentions=entities,
                origin=docs[doc]["author"],
                judgment="Codex source appraisal; immutable KS selector check",
                goldChunk=part["id"],
                chunkDigest=part["digest"],
                selectorDigest=ks_result["selectedContentDigest"],
                sourceVersion=docs[doc]["sourceSha256"],
                textVersion=docs[doc]["textSha256"],
                start=begin,
                end=end,
                support="passage attribution or limitation only",
                ksStatus="resolved",
                ksLocatorMs=verify_ms,
                graphState="staged; see graph receipts for promoted judgments",
            )
        )
    # Deliberately compare local search channels before and after bounded manual annotation.
    # Only the reviewer annotations above enter secondary indexes; never derive search tokens from gold IDs or query strings.
    db = sqlite3.connect(":memory:")
    db.execute("CREATE VIRTUAL TABLE lookup USING fts5(id UNINDEXED, body, entity, summary)")
    db.executemany(
        "INSERT INTO lookup VALUES (?,?,?,?)",
        [(p["id"], p["text"], p["entity"], p["summary"]) for p in parts],
    )
    for t in traces:
        t["ranked"] = {}
        tokens = [
            x
            for x in re.findall(r"[\w]+", t["query"].lower())
            if x
            not in {
                "the",
                "a",
                "in",
                "to",
                "what",
                "which",
                "was",
                "and",
                "did",
                "does",
                "how",
                "of",
                "on",
                "after",
                "people",
            }
        ]
        for column in ("body", "entity", "summary"):
            expr = column + " : (" + " OR ".join('"' + x + '"' for x in tokens) + ")"
            started = time.perf_counter()
            t["ranked"][column] = [
                r[0]
                for r in db.execute(
                    "SELECT id FROM lookup WHERE lookup MATCH ? ORDER BY bm25(lookup),id LIMIT 5", (expr,)
                )
            ]
            t.setdefault("searchMs", {})[column] = round((time.perf_counter() - started) * 1000, 3)
        t["top1"] = {k: (bool(v) and v[0] == t["goldChunk"]) for k, v in t["ranked"].items()}
    negatives = []
    for name, sel, status in [
        ("Missing clinical efficacy", "Berberine doubled lifespan in this TruAge trial.", "not_found"),
        ("Repeated advice without row header", QUOTE, "ambiguous"),
    ]:
        res = ks("DXR04", "locate", docs["DXR04"]["ksCaptureId"], sel, expected=1)
        assert res["status"] == status
        negatives.append(dict(case=name, result=status, count=res["occurrenceCount"]))
    raw = [{k: v for k, v in p.items() if k not in {"summary", "entity"}} for p in parts]
    (RUN / "chunks.jsonl").write_text("".join(json.dumps(p) + "\n" for p in raw), encoding="utf8")
    totals = {k: sum(t["top1"][k] for t in traces) for k in ("body", "entity", "summary")}
    (HERE / "document-traces.jsonl").write_bytes(
        "".join(json.dumps(t, ensure_ascii=False) + "\n" for t in traces).encode()
    )
    by_document = {}
    for doc in docs:
        selected = [t for t in traces if t["doc"] == doc]
        by_document[doc] = {}
        for arm in totals:
            ranked = [t["ranked"][arm] for t in selected]
            by_document[doc][arm] = dict(
                questions=len(selected),
                correctDocumentTop1=sum(bool(r) and r[0].startswith(doc + "-") for r in ranked),
                exactChunkTop1=sum(t["top1"][arm] for t in selected),
                exactChunkAt5=sum(t["goldChunk"] in r for t, r in zip(selected, ranked)),
            )
    data = dict(
        scope="Codex harness; curator-selected source panels; exact selector and PDF/HTML page verification",
        inventory=docs,
        mechanical=dict(unique=len(traces), checked=len(traces), controls=negatives),
        retrieval=dict(denominator=len(traces), top1=totals, byDocument=by_document),
        caseSeriesDiscrepancy=check_case_series_discrepancy(),
        limitations=[
            "Summary and entity indexes use manually curated fields; these in-sample retrieval rates do not estimate out-of-sample quality.",
            "HTML has no native page ordinal. The vignette and the controlled-design limitation have separate source roles.",
        ],
    )
    (HERE / "document-inventory.json").write_bytes((json.dumps(data, indent=2) + "\n").encode())
    print(totals, negatives)


if __name__ == "__main__":
    main()
