"""Build the review table and complete discovery inventory against frozen inputs."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
from capture import HERE, BKS, CACHE, save


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def main():
    rows = read(HERE/"queue.json")["families"]
    prior = read(HERE/"earlier-dispositions.json")
    by_id = {r[key]:r for r in rows for key in ("pmid","nct") if r[key]}
    other = {r["id"]:r for r in prior}
    search = read(HERE/"search.json")
    batches = [*read(CACHE/"pubmed-batches.json"),*read(CACHE/"followup-pubmed.json")]
    sources = {}
    for batch in batches:
        for p in batch["records"]:
            sources[p["pmid"]] = {"id":p["pmid"],"title":p["title"],"url":p["url"],"source":batch["source"]}
    for label,q in search.items():
        if not label.startswith("registry"):
            continue
        for page in q["pages"]:
            for r in page["records"]:
                sources[r["nct"]] = {"id":r["nct"],"title":r["title"],"url":"https://clinicaltrials.gov/study/"+r["nct"],"source":page["source"]}
    companions = {"36515353":"pmid:29599478","29992272":"pmid:31710095","30155270":"pmid:29184669"}
    probes = {"32790648":"Distinct small stage-D HF cohort; NCT03727646. Screen separately from NCT03423342.",
              "NCT03423342":"Original clinical report doi:10.1016/j.jacbts.2022.06.012; 30 HFrEF participants, independent randomized trial. Retrieve dose/time and function endpoints.",
              "37271226":"NR-containing combined metabolic activator. Resolve exact plasma analyte and allocation.",
              "39817194":"Distinguish passive step count from walking performance and identify registration.",
              "NCT03482167":"Likely 12-week aMCI study. Registry enrollment and analyzed sample differ; verify the report link.",
              "NCT03727646":"Match to PMID 32790648 before inclusion.",
              "36936793":"Verify potential overlap with NADPARK before creating any additional family.",
              "31390002":"Verify likely companion to Danish obesity trial; avoid counting twice."}
    for k,s in sources.items():
        if k in by_id:
            s.update(status="in review queue",familyId=by_id[k]["familyId"])
        elif k in companions:
            s.update(status="companion",familyId=companions[k])
        elif k in other:
            s.update(status="prior screen revisited",note=other[k]["scopeReview"])
        elif k in probes:
            s.update(status="prioritized for a later review batch",note=probes[k])
        else:
            s.update(status="retrieved outside decision batch; eligibility unadjudicated")
    save(HERE/"discovery-inventory.json",list(sources.values()))
    header = """# Adult oral NR trial selection

**Decision requested, December 2, 2026.** For each trial family, choose **include**, **defer**, **exclude**, or **clarify**. You can limit inclusion to one arm, outcome or source-inspection depth. Every row is pending John. The 44 cards cover the 30 earlier families, ten additional journal-report candidates, three Qualia registrations and the earlier BES2T BET hold. Two of the three Qualia registrations have versioned preprints. The screening team proposes 29 inclusions, 12 context-only roles and three deferrals. Zero families have entered the owner-approved intake.

## Product decisions to make first

| Decision | What the reviewed evidence permits | Original |
| --- | --- | --- |
| Include Dellinger for Basis blood NAD+ and Jensen for recovery? | In Dellinger, 120 older adults received placebo or the 250/50 or 500/100 mg NR/PT combination for 8 weeks. The lower-dose group's whole-blood NAD+ was about 40% above its own baseline at day 30. Today's captured Basis label lists 250/50 mg NR chloride/PT per serving. Jensen used 1000/200 mg daily and found no detectable strength-recovery advantage after induced injury. Keep the randomized contrast, baseline percentage and retail dose separate. | [Dellinger supplementary table 3](https://pmc.ncbi.nlm.nih.gov/articles/instance/5701244/bin/41514_2017_16_MOESM3_ESM.docx), [Jensen Figures 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/#F3), [Basis label](https://www.elysiumhealth.com/pages/basis-supplement-facts) |
| Include the two Qualia NAD+ reports for whole-blood exposure? | Both used two capsules daily for 28 days and fingerstick dried whole blood assayed by LC-MS/MS. The study formulations and captured retail facts match on 300 mg NR chloride, 234 mg niacinamide, 20 mg total niacin, 50 mg trans-resveratrol and other declared nutrients. A product/label match supports the whole blend. Neither study isolated NR or assessed recovery of force after injury. | [Retail facts](https://www.qualialife.com/shop/qualia-nad), [pilot v4, Methods and Primary endpoint](https://www.medrxiv.org/content/10.1101/2025.03.19.25324259v4.full), [second study v3, §§2.1, 2.6, 3.1–3.2](https://www.medrxiv.org/content/10.1101/2025.05.14.25327611v3.full) |
| How much weight should the Qualia cohorts carry? | Earlier preprints called allocation randomized. The current registrations describe systematic allocation. In the pilot, 92 enrolled and 25 contributed to the endpoint (9 active, 16 placebo); mean changes were +74% and +4% from baseline. In the second, 170 enrolled and 63 contributed (28 active, 35 placebo); +67% and +4%. The first study recruited in two waves. The second paper cites the first as prior work; each names a different NCT. Reported symptom findings differed by sex between studies. Keep cohort flow, sponsor involvement and possible selection into analysis visible. No linked journal version appeared in the medRxiv version registries at capture. | [Pilot registration](https://clinicaltrials.gov/study/NCT06812416), [second registration](https://clinicaltrials.gov/study/NCT06505967), [preprint versions](source-receipts.json) |
| Keep the third Qualia registration on watch? | The arms are formulation versions 1, 2, 3 and placebo; 76 enrolled. The October 2026 record corrects allocation and arm count. No registry results were posted at capture. The names alone do not select a retail edition. | [NCT07132801](https://clinicaltrials.gov/study/NCT07132801) |
| Add an NR-only dose comparison and an exposure/function counterexample? | Conze separates daily doses (100/300/1000 mg), whole blood and week two/week eight. A long-COVID study reports higher NAD+ after oral NR with no significant between-group fatigue difference. These are separate populations and do not test the branded Qualia blend. | [Conze](https://pubmed.ncbi.nlm.nih.gov/31278280/), [long-COVID trial](https://pubmed.ncbi.nlm.nih.gov/41357333/) |

## Review cards

Each card shows the old role and recommended new scope, current finding and one unresolved issue. Full population, intervention, recommendation, source class, requested depth and stable family IDs are in the [queue](queue.json). The [owner export](owner-export.json) separates unreviewed and approved families. A registry link identifies a recorded protocol. An article or versioned preprint supplies reported findings.

| Rank and source | Change in evidence role | Finding | Issue for deep review |
| --- | --- | --- | --- |
"""
    lines = []
    for r in rows:
        title = r["pmid"] or r["nct"]
        link = f'[{title}]({r["sourceUrl"]})'
        if r["registryUrl"] and r["registryUrl"] != r["sourceUrl"]:
            link += f' · [registry]({r["registryUrl"]})'
        lines.append(f'| {r["rank"]}. {link} | {r["priorRole"]} → **{r["proposedRole"]}** | {r["finding"]} | {r["issue"]} |')
    tail = """

## Coverage and uncertainty

The initial PubMed queries returned 32 and 60 records. The focused registry query returned 19 and the broad intervention query returned 130 over two pages. The supplemental heart/brain PubMed search returned 31. Each query reached its final page. The two PubMed searches reported unmapped quoted Qualia or Neurohacker phrases; direct product, registry and preprint searches recovered the Qualia leads. The dated [discovery inventory](discovery-inventory.json) contains **240 distinct source identifiers** (106 PMIDs and 134 NCTs). Of these, 58 identifiers map to the review queue, 11 carry revisited prior dispositions, three are companions, eight are prioritized for later review, and 160 are separately marked unadjudicated. Thus 168 identifiers entered the further-review pool at freeze, including eight for focused follow-up. These counts describe source records. The 44 decision cards describe candidate families, some brought forward from earlier searches; multiple records can refer to one family. Full-population effect estimates and systematic-review coverage require additional review.

The earlier 18 screened-out records were revisited. Dellinger's correction remains attached; an EH301 diet report shares the registry but differs in cohort size and interventions and remains unresolved. The BES2T BET registry still lacks a posted result. A negative biological result, a missing report and a withdrawn zero-enrollment study have different dispositions. See [earlier dispositions](earlier-dispositions.json), [paged searches](search.json), [targeted follow-up](followup.json) and [source captures](source-receipts.json).

Seven new screening questions ran through the existing KS OpenAI Decisions CLI on 39 inputs. All 39 returned a digest-matched receipt. These are model judgments of the evidence supplied, with no automatic threshold or admission step. The routine could not infer NR from either Qualia abstract alone; the tested formulations are explicit in the full methods. Jensen's abstract omitted the full NAD matrix and product detail resolved in Figure 3 and methods. Dellinger's abstract omitted the exploratory function assessments. Reusing old “direct injury” labels would have missed exposure-only studies. [New model receipts](decision-receipts.json), [predicate definitions](decisions.py), [historical receipts](../decision-receipts.json), [module contracts](PROCESS.md).
"""
    (HERE/"REVIEW.md").write_text(header+"\n".join(lines)+tail,encoding="utf8")
    assert len(rows)==44 and len({r["familyId"] for r in rows})==44
    assert all(r["ownerStatus"]=="pending_owner" for r in rows)
    assert len({r["pmid"] for r in rows if r["priorRole"] not in ("new","prior hold outside 30")})==30
    for label,q in search.items():
        pages=q["pages"]
        ids=[i for page in pages for i in (page["pmids"] if label.startswith("pubmed") else [r["nct"] for r in page["records"]])]
        assert len(set(ids))==len(ids)==pages[0]["count"]
        assert pages[-1].get("nextOffset") is None and pages[-1].get("nextToken") is None
    for r in read(HERE/"source-receipts.json").values():
        assert sha256((BKS/r["contentAddressedPath"]).read_bytes()).hexdigest()==r["sha256"]
    decisions=read(HERE/"decision-receipts.json")
    for k,r in decisions.items():
        req=read(CACHE/f"decision-{k}.json")
        assert r["inputDigest"]==sha256(json.dumps(req,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    # Conservative annotations for the explicitly inspected predicates. Uninspected facts
    # stay unknown, including functional results that could be mentioned in a supplement.
    marks = {
        "nr_pt":"35998039 29184669 30668199 32791973 36082508 42211736 NCT03635411",
        "nr_only":"30725213 31412242 32320006 31710095 33492681 36638183 38871717 37159264 42009009 29599478 40459998 37994989 29211728 27721479 31278280 41357333 39548320 41540253 38016950 35235774 42848371 41502156 39044608 41858901 42478598",
        "nad_matrix":"35998039 29184669 32791973 31412242 31710095 33492681 29599478 37994989 29211728 31278280 39548320 41540253 38016950 41502156 39044608 42478598 NCT06812416 NCT06505967",
        "function":"35998039 29184669 30668199 30725213 38871717 37159264 42009009 37994989 41357333",
        "named_product":"35998039 29184669 32791973 36082508 42211736 30668199 NCT06812416 NCT06505967 NCT07132801 NCT03635411",
    }
    resolved = {k:set(ids.split()) for k,ids in marks.items()}
    single_arm=set("29211728 39044608 42211736".split())
    no_nr=set("26936358 32167202 25063205 29878269 25057276 32386566 35927255 34191033 33888596".split())
    assessments=[]
    for r in rows:
        key=r["pmid"] or r["nct"]
        source=r["sourceUrl"]
        result={k:("supported" if key in ids else "unknown") for k,ids in resolved.items()}
        result["adult_oral_nr"]=("absent" if key in no_nr else "mixed-age cohort" if key=="42009009" else "planned" if r["sourceClass"]=="registration" else "supported")
        if key in no_nr:
            for k in ("nr_pt","nr_only","named_product"):
                result[k]="absent for target NR products"
        if key in resolved["nr_pt"] or key in {"NCT06812416","NCT06505967"}:
            result["nr_only"]="absent"
        if key in resolved["nr_only"] and key != "42009009":
            result["nr_pt"]="absent from identified NR arm"
        if key in {"NCT06812416","NCT06505967"}:
            result["nr_pt"]="absent"
        if r["sourceClass"]=="registration":
            result["nad_matrix"]="planned or unknown; no posted outcome"
            result["function"]="planned or unknown; no posted outcome"
        if key in single_arm:
            result["comparator"]="no concurrent placebo"
        elif key in resolved["nr_pt"]|resolved["nr_only"]|{"NCT06812416","NCT06505967","NCT07132801"} and key not in {"36638183","27721479","41858901"}:
            result["comparator"]="planned" if r["sourceClass"]=="registration" else "supported"
        else:
            result["comparator"]="unknown; resolve at arm level"
        evidence=[source]
        if r["registryUrl"] and r["registryUrl"] != source:
            evidence.append(r["registryUrl"])
        receipt_key={"NCT06812416":"qualia-march","NCT06505967":"qualia-may"}.get(key,key)
        assessments.append({"familyId":r["familyId"],"rubricVersion":"adult-oral-nr.v1",
            "sourceJudgments":result,"basis":r["finding"],"openIssue":r["issue"],"sources":evidence,
            "decisionInputDigest":decisions.get(receipt_key,{}).get("inputDigest"),"ownerStatus":"pending_owner"})
    save(HERE/"assessments.json",assessments)
    print(f'{len(rows)} cards; {len(sources)} discovery records; {len(decisions)} verified decision inputs')


if __name__ == "__main__":
    main()
