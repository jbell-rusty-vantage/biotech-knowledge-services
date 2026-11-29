"""Exercise the local writer, witness, duplicate receipt, and every effect page."""
import json
import re
import sys
import requests
from graph_batches import RUN, PIN, h

URL="http://127.0.0.1:14020"
client=requests.Session()
client.trust_env=False
client.headers["x-api-key"]=(RUN/"executor.token").read_text().strip()

def post(path,body):
    r=client.post(URL+path,json=body,timeout=100)
    data=r.json()
    if not r.ok and not (path=="/kg/plan" and "plan" in data):
        raise RuntimeError(str(data)[:1300])
    return data

def run(key):
    if not re.fullmatch("[a-z0-9-]+",key): raise ValueError("Invalid batch name")
    folder=RUN/"batches"/key
    folder.mkdir(parents=True,exist_ok=True)
    def save(file,data):
        (folder/file).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf8")
    body=json.loads((RUN/"intents"/(key+".json")).read_text(encoding="utf8"))
    effect="pilot-20261124-"+key
    receipt=client.get(URL+"/kg/receipt",params={"effectKey":effect}).json()
    if receipt.get("found") and receipt.get("status")=="applied":
        assert (folder/"intent-digest").read_text()==h(json.dumps(body,sort_keys=True)), "effect key belongs to another intent"
        replay="existing applied receipt"
    else:
        result=post("/kg/plan",body)
        plan=result["plan"]
        save("plan.json",plan)
        print(key,plan["outcome"],[(p["proposalId"],p["disposition"],p["reasons"][:1]) for p in plan["proposals"]],flush=True)
        if plan["outcome"]!="applicable":
            print("errors",plan.get("errors"),"subjects",[(s["ref"],s["reasons"]) for s in plan["subjects"] if s.get("reasons")],flush=True)
            raise ValueError(f"{key} cannot be applied: {plan['outcome']}")
        for p in plan["proposals"]:
            assert p["disposition"] in ("admitted","noop_duplicate"),p["disposition"]
        ref={"effectKey":effect,"partialPolicy":"all","planRef":plan["planRef"]}
        witness=post("/kg/admit",ref)
        request=dict(ref,schemaVersion="biotech-knowledge-apply.v2",expectedPlanDigest=plan["planDigest"],intentDigest=plan["binding"]["intentDigest"],witness=witness)
        (folder/"intent-digest").write_text(h(json.dumps(body,sort_keys=True)))
        receipt=post("/kg/apply",request)
        save("receipt.json",receipt)
        assert receipt["outcome"]=="applied",str(receipt.get("failure"))[:500]
        replay=post("/kg/apply",request)["outcome"]
        assert replay=="duplicate",replay
        save("replay.json",{"outcome":replay,"effectKey":effect})
    pages=[]
    cursor=0
    while cursor is not None:
        page=post("/kg/verify-effects",{"effectKey":effect,"cursor":cursor,"pageSize":100})
        pages.append(page)
        assert page["failures"]==0,page
        cursor=page["nextCursor"]
    save("verification.json",pages)
    print(key,replay,"verified",sum(p["checked"] for p in pages),flush=True)

if __name__=="__main__":
    ready=client.get(URL+"/readyz",timeout=10).json()
    assert ready["ready"] and ready["schemaReleaseDigest"]==PIN["schemaReleaseDigest"]
    for batch in sys.argv[1:]: run(batch)
