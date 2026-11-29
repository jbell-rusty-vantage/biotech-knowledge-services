"""Reconcile the frozen local exports and assemble scrubbed cross-arm traces. Offline."""
from collections import Counter, defaultdict
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
RUN = HERE.parents[2] / ".scratch/consumer-longevity-pilot"


def read(path):
    return json.loads(path.read_bytes())


def lines(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]


def emit(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf8")


def company(batch):
    return {"basis": "Elysium", "glycan": "GlycanAge", "glycanage": "GlycanAge",
            "inside": "InsideTracker", "niagen": "Niagen Bioscience", "qualia": "Qualia",
            "systemage": "Generation Lab", "timeline": "Timeline", "truage": "TruDiagnostic"}[batch.split("-")[0]]


def main():
    proof = read(HERE / "graph-proof.json")
    final = read(RUN / "final-export/manifest.json")
    repeated = read(RUN / "after-replay/manifest.json")
    assert proof["exportDigest"] == final["exportDigest"] == repeated["exportDigest"]
    assert all((RUN / "final-export" / name).read_bytes() == (RUN / "after-replay" / name).read_bytes()
               for name in ["nodes.jsonl", "relationships.jsonl"])
    restores = {}
    for path in sorted((RUN / "final-export/restores").glob("*/verify-report.json")):
        report = read(path)
        assert report["ok"] and report["exportDigest"] == final["exportDigest"]
        restores[path.parent.name] = [entry["name"] for entry in report["checks"] if entry["ok"]]
    assert len(restores) >= 2
    reads = read(RUN / "readback.json")
    restored = read(RUN / "readback-restored.json")
    assert len(reads) == 10 and len(restored) == len(reads)
    for original, clone in zip(reads, restored):
        assert original["id"] == clone["id"] and original["rows"] == clone["rows"] and clone["correct"]
    release = read(HERE / "navigation/baseline-freeze.json")["arms"]["lexical"]["release"]
    revision = next(n["properties"]["graphRevision"]["v"] for n in lines(RUN / "final-export/nodes.jsonl")
                    if "KsWriteFence" in n["labels"])
    base = dict(run="consumer-longevity-20261124", **release, graphSnapshot=None, graphRevision=None,
                contractRevision=None, candidateIds=None, selectedIds=None, goldIds=None, sourceLocator=None,
                readWriteRoute=None, planStatus=None, verificationStatus=None, model=None, provider=None,
                latencyMs=None, tokens=None, estimatedUSD=None, costBasis=None)
    records = []
    cohorts = {}
    for name in ["navigation/development.json", "held-out-results.json"]:
        for c in read(HERE / name)["cases"]:
            cohorts[c["id"]] = c["lexical"]["category"]
            for arm in ["lexical", "structured", "feature"]:
                result = c[arm]
                records.append(base | dict(caseId=c["id"], cohort=cohorts[c["id"]], stage="preflight", arm=arm,
                    selectedIds=result["top"], goldIds=c["gold"], readWriteRoute="pinned local workspace",
                    verificationStatus="scored against sealed or development gold", latencyMs=result["elapsedMs"],
                    tokens={"estimatedDiscovery": result["discoveryTokens"]}, estimatedUSD=0,
                    costBasis="local deterministic computation, no API calls", trace=name))
    definitions = {c["id"]: c for c in read(HERE / "navigation/decision-cases.json")["cases"]}
    for arm in ["jev", "openai-decisions", "openai-responses"]:
        path = "navigation/results-" + arm + ".json"
        for result in read(HERE / path)["results"]:
            key = result["id"]
            definition = definitions[key]
            options = {q["id"]: q["id"] for q in definition["input"]["questions"]}
            if "pool" in definition:
                options = {f"c{i}": v for i, v in enumerate(definition["pool"])}
            records.append(base | dict(caseId=key, cohort=cohorts.get(key,"cross-domain decision fixture"),
                stage=result["stage"], arm=arm, contractRevision=result["inputDigest"],
                candidateIds=list(options.values()), selectedIds=[options[k] for k,v in result["values"].items() if v >= .5],
                goldIds=[options[k] for k,v in definition["labels"].items() if v], readWriteRoute="shadow decision",
                verificationStatus="predicate gold compared", model=result["model"], provider=arm,
                latencyMs=result["latencyMs"], tokens=result["usage"], estimatedUSD=result["estimatedUSD"],
                costBasis="provider usage times configured rate", trace=path))
    graph = dict(graphSnapshot=final["exportDigest"], graphRevision=int(revision))
    lookup = {r["id"]:r for r in reads}
    for score in lines(HERE / "eve/score-evidence.jsonl"):
        row = lookup[score["id"]]
        fixed = score["arm"] == "fixed-local-graph"
        entry = base | dict(caseId=row["id"], cohort=score["company"], stage="answer", arm=score["arm"],
            contractRevision=score["questionDefinitionSha256"], goldIds=[score["gold"]],
            readWriteRoute=row["route"] if fixed else "Eve dossier or reviewer response",
            verificationStatus=score["judgment"], trace="eve/score-evidence.jsonl")
        if fixed:
            entry.update(graph, sourceLocator=[r.get("locator") for r in row["rows"]], latencyMs=row["ms"],
                         tokens=0, estimatedUSD=0, costBasis="parameterized local read")
        else:
            entry.update(sourceLocator=score["sourceFields"], provider="Eve direct routes",
                         costBasis="shared mission and role ledger, per-answer allocation unavailable")
        records.append(entry)
    for row in lines(HERE / "eve/qualified-answers.jsonl"):
        records.append(base | graph | dict(caseId=row["id"], cohort=lookup[row["id"]]["company"], stage="review",
            arm=row["arm"], contractRevision=row["questionDefinitionSha256"], sourceLocator=row["evidence"],
            readWriteRoute="frozen read and public source span", verificationStatus=row["scores"],
            provider="Codex subscription", estimatedUSD=0, costBasis="no incremental API calls",
            trace="eve/qualified-answers.jsonl"))
    path = HERE / "pilot-traces.jsonl"
    with path.open("w", encoding="utf8") as out:
        for entry in records:
            out.write(json.dumps(entry, ensure_ascii=False) + "\n")
    counts = defaultdict(Counter)
    replay = {b["batch"]:b for b in read(HERE / "batch-replay.json")}
    for b in proof["batches"]:
        c = counts[company(b["batch"])]
        assert replay[b["batch"]]["outcome"] == "duplicate" and b["plan"] == replay[b["batch"]]["planDigest"]
        c.update(batches=1, admittedProposals=b["proposals"], verifiedEffects=b["verified"], duplicateBatches=1)
    for step in ["projection","adjudication"]:
        b = read(HERE / f"navigation/dxr04-{step}.json")
        counts["TruDiagnostic"].update(documentBatches=1, documentVerifiedEffects=b["verifiedEffects"])
    entities = read(RUN / "coverage-ledger.json")["entities"]
    eve = read(HERE / "eve/mission-results.json")
    for name,c in counts.items():
        c["rejectedEveDrafts"] = 0
        c["heldPanelRows"] = 0
        c["appliedCuratorBatches"] = c["batches"]
    for mission in eve["missions"]:
        if mission["planHTTP"] == 400:
            slug = mission["mission"].removeprefix("evidence-").removesuffix("-v1")
            company_name = {"elysium":"Elysium","generation-lab":"Generation Lab","glycanage":"GlycanAge",
                            "insidetracker":"InsideTracker","niagen":"Niagen Bioscience","qualia":"Qualia",
                            "timeline":"Timeline","trudiagnostic":"TruDiagnostic"}[slug]
            counts[company_name]["rejectedEveDrafts"] += 1
    held_rows = []
    for name,page,reason in read(RUN / "panel-membership.json")["held"]:
        # The two panel readers record a PDF page for TruAge and a pageless vendor listing for Ultimate.
        owner = "InsideTracker" if page is None else "TruDiagnostic"
        counts[owner]["heldPanelRows"] += 1
        held_rows.append(dict(company=owner, member=name, page=page, reason=reason))
    usage = read(HERE / "retrieval/usage.json")
    formulation = read(HERE / "retrieval/ks-formulation-judgment.json")
    formulation_cost = sum(role["estimatedUsd"] for attempt in [formulation["initialNarrowExcerpt"], formulation]
                           for role in attempt["roleUsage"].values())
    costs = dict(eve["estimatedUsd"])
    costs["direct-openai"] += usage["modelEstimatedSubtotalUsd"] + formulation_cost
    for result in read(HERE / "navigation/decision-summary.json")["arms"]:
        key = "direct-jev" if result["arm"] == "jev" else "direct-openai"
        costs[key] = costs.get(key, 0) + result["estimatedUSD"]
    emit(HERE / "pilot-summary.json", dict(release=release, **graph, graphRowsByteIdenticalAfterReplay=True,
        restores=restores, identicalRestoredAnswers=len(reads), countsByCompany=counts, heldPanelRows=held_rows,
        inventory=Counter(x["type"] for x in entities), evidenceStages=Counter(k for x in entities for k in x["proof"]),
        estimatedMeteredUSD={key: round(value, 10) for key,value in costs.items()},
        formulationVerificationUSD=formulation_cost, estimatedSumUSD=round(sum(costs.values()),10),
        billedUSD=None, managedIndex=usage["managedSchemaIndex"], traces=len(records)))


if __name__ == "__main__":
    main()
