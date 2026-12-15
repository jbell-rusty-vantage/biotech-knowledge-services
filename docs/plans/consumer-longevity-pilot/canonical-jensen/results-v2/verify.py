"""Verify the independent live read against the three captured originals."""
from hashlib import sha256
import json
from pathlib import Path
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
STORE = ROOT/".scratch/canonical-jensen/results-v2"
trial = ROOT/".scratch/trial-inspection"
read = json.loads((STORE/"readback.json").read_bytes())
uri = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9675477/fullTextXML"
items = {
    uri: sorted(trial.glob("NCT03754842-*/article.xml")),
    "https://clinicaltrials.gov/api/v2/studies/NCT03754842": sorted(trial.glob("NCT03754842-*/registry.json")),
    "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/73a1/9675477/667b88cf4c1f/jciinsight-7-158314-g191.jpg": [STORE/"jensen-figure-3.jpg"],
}
expected = {
    "TEXT_QUOTE": 10, "BOUNDING_BOX": 3, "JSON_POINTER": 1
}
counts = dict.fromkeys(expected,0)
seen = set()
hashes = set()
for evidence in read["evidence"]:
    kind = evidence["selectorKind"]
    counts[kind] += 1
    raw = next(p.read_bytes() for p in items[evidence["source"]]
               if "sha256:"+sha256(p.read_bytes()).hexdigest() == evidence["hash"])
    hashes.add(evidence["hash"])
    selector = evidence["selector"]
    if kind == "TEXT_QUOTE":
        element = ET.fromstring(raw).find(selector["xpath"])
        value = "".join(element.itertext())
        lo, hi = selector["elementStart"], selector["elementEnd"]
        assert value[lo:hi] == evidence["exact"] == selector["exact"]
        assert value.count(selector["exact"]) == 1
    elif kind == "JSON_POINTER":
        value = json.loads(raw)
        for key in selector["pointer"].strip("/").split("/"):
            value = value[int(key)] if isinstance(value,list) else value[key]
        assert value == evidence["exact"]
    elif kind == "BOUNDING_BOX":
        assert raw.startswith(b"\xff\xd8") and selector["imageSize"] == [764,313]
        assert selector["analyte"] == "NAD+" and selector["figure"] == "3"
        assert selector["bboxXYXY"] == {"A":[0,0,177,152],"B":[355,0,495,153]}[selector["panel"]]
    else:
        raise ValueError(kind)
    seen.add(evidence["locator"])
assert counts == expected
assert len(seen) == 8 and len(hashes) == 3
summary = json.loads((STORE/"summary.json").read_bytes())
plan = json.loads((STORE/"plan.json").read_bytes())
pages = json.loads((STORE/"effect-pages.json").read_bytes())
receipt = json.loads((STORE/"receipt.json").read_bytes())
assert receipt["outcome"] == "applied" and len(plan["proposals"]) == 26
assert sum(page["failures"] for page in pages) == 0
proof = {
    "scope": "Canonical Jensen engineering fixture, pending trial-family inclusion",
    "release": read["marker"], "effectKey":summary["effectKey"],"planDigest":summary["planDigest"],
    "intentBytesSha256":summary["inputHash"], "proposals":len(plan["proposals"]),
    "dispositions":{k:sum(p["disposition"] == k for p in plan["proposals"])
                    for k in sorted({p["disposition"] for p in plan["proposals"]})},
    "applyOutcome":receipt["outcome"], "replayOutcome":summary["replay"],
    "effectsChecked":sum(p["checked"] for p in pages),"failedEffects":sum(p["failures"] for p in pages),
    "pages":len(pages),"afterDuplicateReplay":summary["after"],
    "nativeResults":len(read["domain"]),"outcomesReferenced":len({r["outcome"] for r in read["domain"]}),
    "betweenArmResults":len(read["comparatorFilter"]),"browserPathsForTwoMuscleContrasts":read["browserPathRows"],
    "sourceSnapshotsReopened":sorted(hashes),"sourceLocatorsReopened":len(seen),"evidenceLinksBySelector":counts,
    "outcomes":[{k:r[k] for k in ("uid","name","outcome","contrast","comparator","time","conclusion","priority","analysis")} for r in read["domain"]],
}
print(json.dumps(proof,indent=2))

