"""Replay the original verified plan references under their original effect keys."""
import json
from apply_local import client, post, URL
from graph_batches import RUN
from pathlib import Path

def main():
    results=[]
    for folder in sorted((RUN/"batches").iterdir()):
        if not (folder/"verification.json").exists():continue
        plan=json.loads((folder/"plan.json").read_bytes())
        key="pilot-20261124-"+folder.name
        ref=dict(effectKey=key,partialPolicy="all",planRef=plan["planRef"])
        prior=client.get(URL+"/kg/receipt",params={"effectKey":key}).json()
        assert prior["status"]=="applied"
        witness=post("/kg/admit",ref)
        response=post("/kg/apply",dict(ref,schemaVersion="biotech-knowledge-apply.v2",expectedPlanDigest=plan["planDigest"],intentDigest=plan["binding"]["intentDigest"],witness=witness))
        assert response["outcome"]=="duplicate",response.get("failure")
        results.append(dict(batch=folder.name,effectKey=key,planDigest=plan["planDigest"],outcome="duplicate"))
    path=Path(__file__).with_name("batch-replay.json")
    path.write_text(json.dumps(results,indent=2),encoding="utf8")
    print(len(results),"duplicate receipts on original instance")

if __name__=="__main__":
    main()
