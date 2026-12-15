"""Bounded shadow classification. Results describe evidence supplied to the model."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
import subprocess
from capture import HERE, BKS, CACHE, save


QUESTIONS = {
    "adult_oral_nr":"Does the supplied evidence establish an adult oral NR-containing intervention?",
    "nr_pt":"Is the combination of NR and pterostilbene explicitly administered in an arm?",
    "nr_only":"Is there an NR-only active intervention arm?",
    "nad_matrix":"Are NAD+ results reported for a named specimen or tissue? Other NAD metabolites alone are insufficient.",
    "function":"Is a result on strength, walking, exercise performance, fatigue or injury recovery reported? Merely planned outcomes are insufficient.",
    "comparator":"Does the study compare an NR-containing arm with a concurrent control or within-person randomized crossover control?",
    "named_product":"Does this source explicitly identify a named branded finished formulation that was administered? A branded raw ingredient alone is insufficient."
}


def run(case):
    key, url, state = case
    request = {"state":state[:3950],"questions":[{"id":k,"text":v} for k,v in QUESTIONS.items()]}
    digest = sha256(json.dumps(request,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    save(CACHE / f"decision-{key}.json", request)
    proc = subprocess.run(["node","--env-file=.env","apps/jev/dist/index.js","decide","openai-decisions",
        str(CACHE / f"decision-{key}.json")], cwd=BKS.parents[1]/"platform/agent-knowledge-services",
        capture_output=True,encoding="utf8",timeout=85)
    receipt = {"status":"unavailable","error":"provider CLI returned nonzero","inputDigest":digest}
    if proc.returncode == 0:
        result = json.loads(proc.stdout)
        if result["inputDigest"] != digest or result["arm"] != "openai-decisions":
            raise ValueError("receipt input or provider mismatch")
        receipt = {**result,"status":"returned"}
    return key, {**receipt,"url":url,"at":datetime.now(timezone.utc).isoformat()}


if __name__ == "__main__":
    def read(p):
        return json.loads(p.read_text(encoding="utf8"))
    rows = read(HERE.parent/"roster.json")
    papers = {p["pmid"]:p for b in [read(BKS/".scratch/first-screen/pubmed.json"),*read(CACHE/"pubmed-batches.json")] for p in b["records"]}
    keys = [r["pmid"] for r in rows] + ["39548320","35235774","38016950","41540253","41357333","41502156","42848371"]
    cases = [(k,papers[k]["url"],papers[k]["title"]+" "+papers[k]["abstract"]) for k in keys]
    for k in ["qualia-march","qualia-may"]:
        record = read(CACHE/(k+".raw"))["collection"][-1]
        cases.append((k,"https://doi.org/"+record["doi"],record["title"]+" "+record["abstract"]))
    receipts = read(HERE/"decision-receipts.json") if (HERE/"decision-receipts.json").exists() else {}
    pending = [c for c in cases if receipts.get(c[0],{}).get("status") != "returned"]
    with ThreadPoolExecutor(max_workers=2) as pool:
        for key, receipt in pool.map(run,pending):
            receipts[key] = receipt
            save(HERE/"decision-receipts.json",receipts)
