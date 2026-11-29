"""Export scrubbed per-call facts from the captured local runtime streams."""
from collections import Counter
from datetime import datetime
from hashlib import sha256
import json
from run import HERE, RUN, STORE

def read(path): return json.loads(path.read_text(encoding="utf8"))
def digest(path): return sha256(path.read_bytes()).hexdigest()
def elapsed(a,b):
    if a is None or b is None: return None
    if isinstance(a,int) and isinstance(b,int): return b-a
    return int((datetime.fromisoformat(b)-datetime.fromisoformat(a)).total_seconds()*1000)
traces=[]
missions=[]
for f in sorted((RUN/"eve-audits").glob("evidence*.json")):
    audit=read(f)
    mid=audit["mission"]
    spec=read(STORE/mid/"spec.json")
    rolefiles={}
    events={}
    for s in (RUN/"eve-streams"/mid).glob("*.jsonl"):
        records=[]
        for line in s.read_text(encoding="utf8").split("\n"):
            if not line: continue
            batch=json.loads(line)
            for e in batch.get("facts",[]):
                if e["type"]=="child.opened": rolefiles[e["data"]["sessionId"]]=e["data"]["name"]
                records.append((batch.get("at"),e["type"],e["data"]))
        events[s.stem]=records
    for sid,records in events.items():
        role=rolefiles.get(sid,"lead")
        model=spec["model"] if role=="lead" else spec["subagents"][0]["model"]
        starts={}; ends={}; tools={}; stages={}; outcomes={}
        for stamp,kind,d in records:
            if kind=="model.started": starts[d["runId"]]=stamp
            if kind=="model.settled": ends[d["runId"]]=stamp
            if kind=="call.requested":
                owner=d.get("owner",{}).get("runId")
                name=d["capability"]["name"]
                tools[d["callId"]]=name
                stages.setdefault(owner,[]).append(name)
            if kind=="call.settled": outcomes[d["callId"]]=d["outcome"]
        for stamp,kind,d in records:
            if kind!="usage.recorded" or d.get("owner",{}).get("callId"): continue
            u=d["usage"]; rid=d.get("owner",{}).get("runId"); provider=model["route"]
            price=(1,5,.05,1.25) if provider=="direct-openai" else (2,10,.1,2.5)
            fresh=max(0,u["inputTokens"]-u["cacheReadTokens"]-u["cacheWriteTokens"])
            cost=(fresh*price[0]+u["outputTokens"]*price[1]+u["cacheReadTokens"]*price[2]+u["cacheWriteTokens"]*price[3])/1e6
            traces.append({"mission":mid,"case":mid.removeprefix("evidence-").removesuffix("-v1"),"role":role,
                "model":model["id"],"provider":provider,"toolsRequested":stages.get(rid,[]),"latencyMs":elapsed(starts.get(rid),ends.get(rid)),
                "usage":{k:v for k,v in u.items() if k.endswith("Tokens")},"estimatedUsd":round(cost,8),
                "basis":"token estimate at standard rates; assumes 30-minute OpenAI / 5-minute Anthropic cache writes","billedUsd":None})
    files=STORE/mid/"artifacts"
    outputs={str(p.relative_to(files)).replace("\\","/"):digest(p) for p in files.rglob("*") if p.is_file() and "input" not in p.relative_to(files).parts}
    plan=files/"graph/plans/source.plan-summary.json"
    parsed=read(plan) if plan.is_file() else {}
    missions.append({"mission":mid,"effectiveBudget":spec["budget"],"revision":next((p.stem for p in (STORE/mid/"contracts").glob("*.json")),None),
        "outputsSha256":outputs,"plan":parsed.get("outcome"),"planHTTP":parsed.get("status"),"proposalDispositions":[p.get("disposition") for p in parsed.get("proposals",[])],
        "sessions":[{"role":s["role"],"model":s["models"][-1],"toolCounts":dict(Counter(s["tools"])),"lastTurn":s["turns"][-1:] } for s in audit["sessions"]]})
(HERE/"model-calls.jsonl").write_text("".join(json.dumps(t)+"\n" for t in traces),encoding="utf8")
totals={p:round(sum(t["estimatedUsd"] for t in traces if t["provider"]==p),6) for p in ["direct-openai","direct-anthropic"]}
(HERE/"mission-results.json").write_text(json.dumps({"missions":missions,"estimatedUsd":totals,"billedUsd":None,"otherMeters":"not reported by Eve; includes built-in bash and web_fetch requests with unavailable cost"},indent=2)+"\n",encoding="utf8")
print(len(traces),totals,[(m["mission"],m["plan"]) for m in missions])
