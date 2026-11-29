"""Retrospective adjudication of original deliverables and fixed graph reads. No model calls."""
from hashlib import sha256
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
RUN=ROOT/".scratch/consumer-longevity-pilot"
def archived(path):
    if path.parent==RUN and path.name in ("readback.json","score-locators.json"):
        frozen=RUN/"score-freeze"/path.name
        if frozen.exists(): return frozen
    return path
def load(path): return json.loads(archived(path).read_bytes())
def digest(path): return sha256(archived(path).read_bytes()).hexdigest()
def exists_pointer(data,path):
    for key in path.strip("/").split("/"):
        data=data[int(key)] if isinstance(data,list) else data[key]
    return data is not None

# Fixed judgments made from the stored answers, before computing aggregates.
# Columns: cohort, gold, Eve field pointers, Eve answer / precise locator, explanation,
# graph source locator, graph evidence limitation.
cases=[
 ("qualia","1,400 mg fisetin per six capsules on DSLD 320866 L202",["/edition","/members/0","/sources/0"],1,1,
  "Supplies the label ID, serving basis, row 1 and amount.","DSLD 320866, ingredientRows order 1","Amount and edition resolved."),
 ("qualia","No significant change in the branded study's prespecified primary biomarkers",["/evidence/0","/evidence/1"],1,1,
  "Names the four markers, reports their null result, and contrasts the marketing claim with the uncontrolled trial.","PMID 42196384, abstract results","Result record resolves to the null result. The returned row omits the text of the marketing claim."),
 ("timeline","250 mg urolithin A in the gelatin softgel of worked Example 2, used in the Example 3 study",["/evidence/3","/conflicts/2"],1,1,
  "Credits the 250 mg gelatin capsule, the study design and Examples 2 and 3 as a joint section locator. The answer leaves the cross-reference implicit.","Patent Example 2, fill and shell tables","Read names Example 3; its resolved locator quotes the Example 2 shell table. Example 3's explicit cross-reference is a separate passage."),
 ("timeline","Abstain from assigning the patent's gelatin shell to the vegan edition",["/evidence/1","/evidence/3","/conflicts/2"],1,1,
  "Identifies both editions and explicitly withholds equivalence.","Retail page, How to use","No connection returned on this graph, with a positive retail vegan locator. The answer does not return the patent-side locator."),
 ("niagen","300 mg nicotinamide riboside chloride per capsule on DSLD 323170",["/members/0","/evidence/0"],1,1,
  "Names the chloride form, one-capsule amount and ingredientRows[0].","DSLD 323170, ingredientRows order 1","Amount returned with a chloride identity; the resolved label row supplies the unit."),
 ("elysium","50 mg pterostilbene accompanies 250 mg NR chloride per two capsules",["/members/0","/members/1","/evidence/0"],1,1,
  "Lists both actives and the quantities, linked to Supplement Facts.","Basis, Supplement Facts","Returned named compound and amount; the resolved facts panel contains both actives."),
 ("trudiagnostic","Berberine is vendor advice in the HbA1c row of the archived PDF, page 16",["/members/7","/members/8","/evidence/2"],0,0,
  "Lists analytes and interventions separately; the combined pages 15–16 locator quotes EPO in CKD. It does not place berberine in the HbA1c row.","Archived DXR04, page 16 HbA1c row at offset 16270","Correct page, row and offset. The read does not show the duplicate phrase on page 15."),
 ("generation-lab","SystemAge organ/system ages are inferred and commercial model build is unknown",["/members/inferred/0","/evidence/0","/gaps/1"],1,1,
  "Distinguishes vendor age estimates from organ measurements; assigns the introduction as source and leaves the build unknown.","SystemAge product introduction, 21-system output","Role INFERRED and version UNKNOWN."),
 ("insidetracker","ApoB is explicitly listed in the US Ultimate panel",["/offers/0","/members/categories/Heart Health","/evidence/0","/conflicts/0"],0,1,
  "Returns ApoB in a platform-wide category and names the Ultimate subsection, but declines exact per-plan assignment. The named subsection would answer the question.","Blood test page, Choose your plan today / Ultimate Plan","Exact returned sentence explicitly mentions both Ultimate and ApoB."),
 ("glycanage","The age on page 4 of the female report is an inferred model output",["/members/6","/evidence/1","/evidence/2"],1,0,
  "Calls age an inferred model output. Its citations point to indices on pages 6 and 12–17 or advice on pages 7–8, and omit the page 4 age panel.","Female v3.1 sample report, page 4 Biological age","Role INFERRED with page 4 locator."),
]
answers=load(RUN/"readback.json")
locators={r["id"]:r for r in load(RUN/"score-locators.json")}
assert len(answers)==len(cases)==10
files=[p for p in (RUN/"eve-store/missions").glob("evidence-*-v1/artifacts/findings.json")
       if p.parent.parent.name in {f"evidence-{case[0]}-v1" for case in cases}]
files += [RUN/"readback.json",RUN/"score-locators.json",RUN/"eve-store/missions/evidence-tru-row-review-v1/artifacts/review.json",HERE.parent/"readback.mjs"]
pins={str(p.relative_to(ROOT)).replace("\\","/"):digest(p) for p in sorted(files)}
pin_path=HERE/"score-inputs.json"
if "--freeze" in sys.argv:
    with pin_path.open("x",encoding="utf8") as f: json.dump(pins,f,indent=2);f.write("\n")
if load(pin_path)!=pins: raise ValueError("Input editions changed; the recorded scientific judgments require a new review")
query_pin=digest(HERE.parent/"readback.mjs")
rows=[]
for i,(bank,row) in enumerate(zip(cases,answers),1):
    cohort,gold,pointers,answer,precise,reason,section,graph_reason=bank
    qid=f"Q{i:02d}"
    assert row["id"]==qid
    source=RUN/"eve-store/missions"/f"evidence-{cohort}-v1/artifacts/findings.json"
    assert all(exists_pointer(load(source),p) for p in pointers)
    loc=locators[qid]; observed=row["rows"][0]
    assert loc["locator"]==observed["locator"] and loc["sourceHash"]==observed["sourceHash"] and loc["exact"]
    base={"id":qid,"domain":"supplement" if i<=6 else "diagnostic","company":cohort,
          "question":row["question"],"gold":gold,"questionDefinitionSha256":query_pin}
    # Disagreement disclosure requires both sides within the answer. Correctly selecting
    # an edition or row, without surfacing the competing observation, earns answer credit only.
    contradiction_eve={2:1,4:1,7:0}.get(i)
    contradiction_graph={2:0,4:0,7:0}.get(i)
    rows.append({**base,"arm":"original-eve","answer":answer,"locator":precise,
                 "contradiction":contradiction_eve,"abstention":1 if i==4 else None,"falseMerge":0,"unsupportedEfficacy":0,
                 "sourceFields":pointers,"artifactSha256":digest(source),"judgment":reason})
    rows.append({**base,"arm":"fixed-local-graph","answer":int(row["correct"]),"locator":int(bool(loc["exact"]) and loc["page"]==observed["page"]),
                 "contradiction":contradiction_graph,"abstention":int(not observed["linked"]) if i==4 else None,
                 "falseMerge":0,"unsupportedEfficacy":0,"locatorID":loc["locator"],"sourceURL":loc["url"],"sourceHash":loc["sourceHash"],
                 "resolvedPassageSha256":sha256(loc["exact"].encode()).hexdigest(),"sourceSection":section,"page":loc["page"],
                 "artifactSha256":digest(RUN/"readback.json"),"locatorResolutionSha256":digest(RUN/"score-locators.json"),
                 "judgment":graph_reason})
    if i==7:
        source=RUN/"eve-store/missions/evidence-tru-row-review-v1/artifacts/review.json"
        a=load(source); assert a["page"]==16 and a["ranked_chunk_id"]=="DXR04-14" and "HbA1c" in a["row"]
        rows.append({**base,"arm":"followup-eve-review","answer":1,"locator":1,"contradiction":1,"abstention":None,
                     "falseMerge":0,"unsupportedEfficacy":0,"page":16,"sourceFields":["/row","/ranked_chunk_id","/ambiguity","/efficacy_judgment"],
                     "artifactSha256":digest(source),"judgment":"Recovered the HbA1c row, distinguished competing chunks and scoped the inference to vendor advice."})
(HERE/"score-evidence.jsonl").write_text("".join(json.dumps(r)+"\n" for r in rows),encoding="utf8")
for arm in ["original-eve","fixed-local-graph","followup-eve-review"]:
    for dom in ["supplement","diagnostic"]:
        group=[r for r in rows if r["arm"]==arm and r["domain"]==dom]
        if group:
            print(arm,dom,{k:(sum(r[k] for r in group if r[k] is not None),sum(r[k] is not None for r in group))
                           for k in ["answer","locator","contradiction","abstention","falseMerge","unsupportedEfficacy"]})
