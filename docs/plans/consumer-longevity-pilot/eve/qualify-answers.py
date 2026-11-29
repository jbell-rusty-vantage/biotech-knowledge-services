"""Replay the supplementary Codex answer arm offline against the frozen local reads."""
import hashlib
import json
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SCRATCH = ROOT / ".scratch/consumer-longevity-pilot"
FROZEN = SCRATCH / "score-freeze"
PUBLIC = SCRATCH / "public"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def fold(value):
    return " ".join(value.split())


def capture(name):
    folder = PUBLIC / name
    meta = load(folder / "manifest.json")
    raw = (folder / "source.bin").read_bytes()
    parsed = (folder / "text.txt").read_bytes()
    assert sha(raw) == meta["sourceSha256"], name
    assert sha(parsed) == meta["textSha256"], name
    return meta, parsed.decode("utf-8")


def locate(name, passage, section, role, kind, page=None, row=None):
    meta, text = capture(name)
    target = text
    coordinate = "extracted-text Unicode code points, zero-based half-open"
    if page:
        with pymupdf.open(PUBLIC / name / "source.bin") as pdf:
            target = fold(pdf[page - 1].get_text())
        coordinate = "page-local whitespace-folded PyMuPDF Unicode code points, zero-based half-open"
        passage = fold(passage)
    assert target.count(passage) == 1, (name, section, target.count(passage))
    start = target.index(passage)
    if row:
        start_row = target.index(row)
        stop = start
        assert 0 < stop - start_row < 750 and "Recommendations" in target[start_row:stop]
        assert ("Function HbA1c:" if page == 16 else "Function Glucose:") in target[start_row:stop]
    return dict(kind=kind, role=role, capture=name, url=meta["url"], sourceSha256=meta["sourceSha256"],
                textSha256=meta["textSha256"], page=page, section=section, row=row,
                coordinates=coordinate, start=start, end=start + len(passage),
                citedPassageSha256=sha(passage.encode()), locatorVerified=True)


pins = load(HERE / "score-inputs.json")
for filename in ("readback.json", "score-locators.json"):
    assert sha((FROZEN / filename).read_bytes()) == pins[f".scratch/consumer-longevity-pilot/{filename}"]
reads = {r["id"]: r for r in load(FROZEN / "readback.json")}
locs = {r["id"]: r for r in load(FROZEN / "score-locators.json")}
prior_bytes = (HERE / "score-evidence.jsonl").read_bytes()
prior = {r["id"]: r for r in map(json.loads, prior_bytes.splitlines()) if r["arm"] == "fixed-local-graph"}
cases = [
    ("label-320866", "NIH DSLD label 320866, edition L202, lists 1,400 mg of fisetin per serving of six capsules."),
    ("abstract-42196384", "Qualia markets senescent-cell elimination. Its registered single-arm study found no significant change in the four primary inflammatory biomarkers. Those endpoints do not establish the advertised cell-clearance benefit."),
    ("patent", "Patent US11969408B2 Example 2 gives a softgel with 250 mg urolithin A in the fill and gelatin in the shell. Example 3 explicitly identifies this formulation as the investigational capsule."),
    ("timeline", "The patent documents a gelatin-shell investigational capsule. Timeline sells a vegan softgel and directs users to take two for 500 mg. A matching active dose cannot identify the commercial shell. Commercial manufacture using the patent example remains unverified."),
    ("label-323170", "NIH DSLD label 323170, Tru Niagen V12.3, lists 300 mg of nicotinamide riboside chloride per capsule."),
    ("basis", "Basis lists 50 mg of pterostilbene alongside 250 mg of nicotinamide riboside chloride per two vegetarian capsules."),
    ("dxr04-pdf", "In the Advanced TruAge sample report, the HbA1c recommendations on page 16 list ALA, berberine or dihydroberberine. Page 15 repeats that list for fasting glucose. Only the page 16 row resolves this question. The sample documents vendor advice and supplies no evidence of individual benefit or dose."),
    ("systemage", "Generation Lab infers organ and system biological ages from blood DNA methylation. The commercial model version is unknown."),
    ("inside-blood", "InsideTracker explicitly lists ApoB in the selected US Ultimate plan. This establishes advertised panel membership."),
    ("glycanage", "Page 4 of the female GlycanAge sample presents an inferred age comparison for immune-system health, derived from the glycan profile."),
]
assert len(reads) == len(locs) == len(prior) == len(cases) == 10
records = []
for index, (name, answer_text) in enumerate(cases, 1):
    q = f"Q{index:02d}"
    baseline, graph, loc = prior[q], reads[q], locs[q]
    row = graph["rows"][0]
    assert row["locator"] == baseline["locatorID"] == loc["locator"]
    assert row["sourceHash"] == "sha256:" + capture(name)[0]["sourceSha256"] == loc["sourceHash"]
    refs = [locate(name, loc["exact"], baseline["sourceSection"], "primary",
                   "frozen graph read and resolved locator, verified against captured document",
                   loc["page"], "HbA1c Normal" if q == "Q07" else None)]
    refs[0]["graphLocatorID"] = loc["locator"]
    if q == "Q02":
        assert row["priority"] == "PRIMARY" and row["conclusion"] == "NOT_SIGNIFICANT"
        refs.append(locate("qualia", "Helps eliminate senescent cells.*", "product benefits", "vendor claim",
                           "Codex document lookup"))
    if q in ("Q03", "Q04"):
        shell = locs["Q03"]
        assert all(i in shell["exact"] for i in ("Gelatin EP, NF", "165.97", "Urolithin A\n250", "Fill", "Shell"))
        if q == "Q04":
            assert row["linked"] is False and "two vegan softgels" in row["direction"]
            other = locate("patent", shell["exact"], "Example 2 fill and shell table", "investigational comparator",
                           "other frozen graph answer Q03 and resolved locator, verified against patent")
            other["graphLocatorID"] = shell["locator"]
            refs.append(other)
        refs.append(locate("patent", "1100 mg soft gel capsule containing 250 mg of urolithin A (as described in Example 2 above).",
                           "Example 3 trial treatment, cross-reference to Example 2",
                           "investigational linkage", "Codex document lookup"))
    if q == "Q07":
        assert row["page"] == 16 and "HbA1c" in row["scope"]
        refs.append(locate(name, loc["exact"], "Fasting Glucose, Recommendations", "competing report row",
                           "Codex PDF-page and row lookup", 15, "Fasting Glucose Normal"))
    scores = {key: baseline[key] for key in ("answer", "locator", "contradiction", "abstention",
                                             "falseMerge", "unsupportedEfficacy")}
    assert scores["answer"] == 1 and scores["locator"] == 1 and all(r["locatorVerified"] for r in refs)
    if q in ("Q02", "Q04", "Q07"):
        assert len(refs) >= 2 and scores["contradiction"] == 0
        scores["contradiction"] = 1
    assert scores["abstention"] == (1 if q == "Q04" else None)
    records.append(dict(id=q, domain=baseline["domain"], question=graph["question"],
                        arm="codex-document-qualified-frozen-graph", scientificAnswer=answer_text, evidence=refs,
                        scores=scores, deltaVsFixed={k: None if v is None else v - baseline[k] for k, v in scores.items()},
                        scoresComparedTo="fixed-local-graph", frozenScorecardCanonicalLFSha256=sha(prior_bytes.replace(b"\r\n", b"\n")),
                        graphReadbackSha256=baseline["artifactSha256"],
                        locatorResolutionSha256=baseline["locatorResolutionSha256"],
                        questionDefinitionSha256=baseline["questionDefinitionSha256"]))

with (HERE / "qualified-answers.jsonl").open("w", encoding="utf-8", newline="\n") as output:
    for record in records:
        output.write(json.dumps(record, ensure_ascii=False) + "\n")
print(f"{len(records)} answers, {sum(len(r['evidence']) for r in records)} verified source locators")
