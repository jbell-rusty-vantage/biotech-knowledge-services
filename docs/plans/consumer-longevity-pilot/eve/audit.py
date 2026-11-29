"""Save raw Eve stream under ignored storage, emit only model and tool usage facts."""
import argparse
import json
from pathlib import Path
from run import call, RUN, HERE

def audit(mission):
    status, body=call("/missions/"+mission)
    if status!=200:
        return {"mission":mission,"status":status}
    result=json.loads(body)
    sessions=[]
    def walk(session, role):
        status, data=call(f"/eve/v1/session/{session}/stream?follow=false")
        raw=RUN/"eve-streams"/mission/(session+".jsonl")
        raw.parent.mkdir(parents=True,exist_ok=True)
        raw.write_text(data, encoding="utf8")
        events=[]
        for line in data.split("\n"):
            if line.startswith("{"):
                events.extend(json.loads(line).get("facts",[]))
        models=[]
        usage=[]
        calls=[]
        outcomes=[]
        children=[]
        for event in events:
            kind=event["type"]
            d=event.get("data") or {}
            if kind=="model.started":
                models.append(d.get("modelId"))
            if kind=="usage.recorded" and not (d.get("owner") or {}).get("callId"):
                usage.append({k:v for k,v in d.get("usage",{}).items() if isinstance(v,(float,int))})
            if kind=="call.requested":
                calls.append(d.get("capability",{}).get("name"))
            if kind in ("turn.settled","turn.paused","interaction.opened"):
                outcomes.append([kind,d.get("outcome"), (d.get("request") or {}).get("kind")])
            if kind=="child.opened":
                children.append((d["sessionId"], d["name"]))
        sessions.append({"role":role,"models":models,"usage":usage,"tools":calls,"turns":outcomes,"streamStatus":status})
        for child, childrole in set(children):
            walk(child,childrole)
    walk(result["sessionId"], "lead")
    return {"mission":mission,"outputs":result["outputs"],"sessions":sessions}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("missions",nargs="+")
    args=p.parse_args()
    for m in args.missions:
        record=audit(m)
        dest=RUN/"eve-audits"/(m+".json")
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(json.dumps(record,indent=2)+"\n",encoding="utf8")
        print(m, "outputs",[(v["name"],v["present"]) for v in record.get("outputs",[])],"roles",[(s["role"],s["models"][-1:] or [],len(s["usage"]),s["tools"][-4:],s["turns"][-1:]) for s in record.get("sessions",[])])
