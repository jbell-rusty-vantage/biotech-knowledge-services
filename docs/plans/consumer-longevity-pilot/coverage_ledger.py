"""Inventory the complete pilot export. Resolve graph edges to checked source spans."""
import argparse
from collections import defaultdict
import json
from graph_batches import PIN, PROOF, PUBLIC, RUN, h

KINDS={"Organization":"companies","Person":"people","ProductVariant":"products","ChemicalSubstance":"compounds",
       "IngredientMaterial":"compounds","LabTest":"tests","Metric":"markers","AlgorithmVersion":"algorithms",
       "Study":"studies","SourceSnapshot":"assets"}
def read(p):return json.loads(p.read_bytes())
def entries(p):
    with p.open(encoding="utf8") as stream:
        return [json.loads(line) for line in stream]
def domain(key):
    return "Diagnostics" if key.startswith(("truage","systemage","inside","glycan","trucase","dxr")) else "Supplements"

def main(export):
    graph=RUN/export
    manifest=read(graph/"manifest.json")
    nodes={n["elementId"]:n for n in entries(graph/"nodes.jsonl")}
    byuid={n["properties"]["uid"]:n for n in nodes.values() if "uid" in n["properties"]}
    rels=entries(graph/"relationships.jsonl")
    member=defaultdict(set); proof={}; verified_locs={}
    text_versions={}
    for p in PUBLIC.glob("*/manifest.json"):
        m=read(p)
        if not {"sourceSha256","textSha256"}<=m.keys():continue
        if not (p.parent/"text.txt").exists() or not (p.parent/"source.bin").exists(): continue
        body=(p.parent/"text.txt").read_bytes(); raw=(p.parent/"source.bin").read_bytes()
        if h(body)[7:]==m["textSha256"] and h(raw)[7:]==m["sourceSha256"]:
            text_versions[m["sourceSha256"],m["textSha256"]]=body.decode()
    p=RUN/"DXR04"
    txt=(p/(PROOF["textVersionHash"]+".md")).read_bytes()
    assert h(txt)[7:]==PROOF["textVersionHash"] and h((p/"source.pdf").read_bytes())[7:]==PROOF["sourceSha256"]
    text_versions[PROOF["sourceSha256"],PROOF["textVersionHash"]]=txt.decode()
    summaries=[]
    for folder in sorted((RUN/"batches").iterdir()):
        if not (folder/"verification.json").exists():continue
        key=folder.name
        plan=read(folder/"plan.json");receipt=read(folder/"receipt.json"); pages=read(folder/"verification.json")
        assert receipt["outcome"]=="applied" and sum(p["failures"] for p in pages)==0
        effect_count=sum(p["checked"] for p in pages)
        replay=read(folder/"replay.json")["outcome"]
        assert replay=="duplicate"
        summaries.append(dict(batch=key,domain=domain(key),proposals=len(plan["proposals"]),verified=effect_count,
            digest=plan["binding"]["intentDigest"],plan=plan["planDigest"],replay=replay))
        for sub in plan["subjects"]:
            uid=sub["uid"]
            if uid in byuid:member[uid].add(domain(key))
        for src in plan["sources"]:
            uid=src["snapshotUid"]
            member[uid].add(domain(key))
            snap=byuid[uid]["properties"]
            for loc in src["locators"]:
                rec=byuid[loc["uid"]]["properties"]; selector=json.loads(rec["selectorJson"])
                digest=selector["basis"].removeprefix("text-version/")
                text=text_versions.get((snap["contentHash"][7:],digest))
                if text is None:continue
                start,end=selector["refinedBy"]["start"],selector["refinedBy"]["end"]
                if not rec["exact"] or text[start:end]!=rec["exact"]:raise ValueError("Locator mismatch "+loc["uid"])
                verified_locs[loc["uid"]]=uid
                proof[uid]=loc["uid"]
    supported={}; targets=defaultdict(set)
    for r in rels:
        a=nodes[r["start"]]["properties"].get("uid");o=nodes[r["end"]]["properties"].get("uid")
        if r["type"]=="HAS_EVIDENCE" and o in verified_locs: supported[a]=o
        if r["type"] in ("HAS_SUBJECT","HAS_OBJECT","ASSERTED_BY"):targets[a].add(o)
    for a,loc in supported.items():
        for uid in targets[a]:
            if uid:proof.setdefault(uid,loc)
    reviewed={}
    for r in rels:
        if r["type"]!="ASSESSES":continue
        adj=nodes[r["start"]]["properties"]
        assertion=nodes[r["end"]]["properties"].get("uid")
        if assertion not in supported or adj.get("verdict")!="DIRECTLY_SUPPORTED":continue
        ev=next((nodes[e["end"]]["properties"]["uid"] for e in rels if e["start"]==r["start"]
                 and e["type"]=="HAS_EVIDENCE" and e["properties"].get("origin")=="VERIFIER_FOUND"
                 and e["properties"].get("role")=="SUPPORTS"),None)
        if ev not in verified_locs:continue
        for edge in rels:
            if edge["start"]==r["end"] and edge["type"]=="HAS_SUBJECT":
                reviewed[nodes[edge["end"]]["properties"]["uid"]]=adj["uid"]
        reviewed[verified_locs[ev]]=adj["uid"]
    result=[]
    for uid,n in byuid.items():
        kind=next((v for k,v in KINDS.items() if k in n["labels"]),None)
        if not kind:continue
        if kind=="studies" and n["properties"].get("studyKind") in ["CASE_REPORT","CASE_SERIES"]:kind="cases"
        if not member[uid]:raise ValueError("Unmapped domain for "+uid)
        refs={"ingested":"export:"+manifest["exportDigest"]+"#"+uid}
        if uid in proof: refs["sourced"]=proof[uid]
        if uid in reviewed and uid in proof:refs["reviewed"]=reviewed[uid]
        result.append(dict(type=kind,uid=uid,domains=sorted(member[uid]),proof=refs))
    result.sort(key=lambda x:(x["type"],x["uid"]))
    ledger=dict(schema="biotech.coverage-ledger.v1",environment="local",at=manifest["finishedAt"],
        scope="consumer-longevity",release=PIN["releaseId"],graphRef="bks-longevity-20261124",observedTypes=sorted(set(KINDS.values())|{"cases"}),entities=result)
    (RUN/"coverage-ledger.json").write_text(json.dumps(ledger,indent=2),encoding="utf8")
    from pathlib import Path
    out=Path(__file__).parent/"graph-proof.json"
    out.write_text(json.dumps(dict(graph=ledger["graphRef"],release=PIN["schemaReleaseDigest"],exportDigest=manifest["exportDigest"],
        counts=manifest["counts"],batches=summaries,verifiedSourceLocators=len(verified_locs)),indent=2),encoding="utf8")
    print("Inventoried",len(result),"entities and",len(verified_locs),"verified locators.")

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("export");main(parser.parse_args().export)
