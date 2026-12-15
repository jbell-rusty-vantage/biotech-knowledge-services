"""Render the reviewed first screen. The immutable dated queue has no owner decisions."""
from collections import Counter
from pathlib import Path
import json
from capture import HERE, BKS, CACHE, save


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def pm(pmid):
    return f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"


def reg(nct):
    return f"https://clinicaltrials.gov/study/{nct}"


# Source-reviewed roles relative to this mission. Omitted numeric fields require full extraction.
roles = {
    "35998039": ("both", "1000 mg NR + 200 mg PT daily; older adults; strength followed through day 30 after injury. Whole blood and bulk muscle gave different NAD+ results. No detectable strength-recovery benefit at the measured visits.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/#F4"),
    "29184669": ("both", "120 adults aged 60–80; 250/50 or 500/100 mg NR/PT daily vs placebo for 8 weeks. By day 30, whole-blood NAD+ averaged about 40% and 90% above baseline. Review the separate placebo contrast and exploratory mobility analyses.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5701244/"),
    "30668199": ("function", "EH301 vs placebo in ALS over 4 months; muscle grading and disease-specific function. Attrition and shared registration limit interpretation.", None),
    "32791973": ("exposure", "Four twice-daily NR/PT dose pairs for two days in hospitalized AKI; LC-MS whole-blood NAD+ at 48 h. Dose steps have only one placebo subject each.", None),
    "36082508": ("context", "Named Basis at standard/double dose vs placebo for 6 months; liver fat primary endpoint null. No target functional or NAD+ contrast established by abstract.", None),
    "42211736": ("context", "250/50 mg NR/PT daily for 7 days in 40 women; single-arm symptom and urinary B3 catabolite results. Urinary methylated products answer a different exposure question.", None),
    "30725213": ("function", "Acute NR vs placebo crossover in younger and older men; torque, exercise fatigue and oxygen uptake. Erythrocyte NADH and NADPH are different analytes from NAD+.", None),
    "31412242": ("exposure", "12 older men, 1 g/day NR vs placebo in a 21-day crossover. Muscle NAAD and clearance products rose; assess native NAD+ independently of the pathway summary.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6702140/"),
    "32320006": ("exposure", "13 adults; 1 g/day NR vs placebo for 6 weeks, crossover; muscle NAAD and methyl-nicotinamide increased. Confirm the native NAD+ contrast in the metabolite panel.", None),
    "31710095": ("exposure", "40 insulin-resistant men; 1 g NR twice daily vs placebo for 12 weeks. Steady-state muscle NAD+ unchanged. Reconcile the primary and companion reports.", None),
    "33492681": ("exposure", "Eight men, 1 g/day NR vs placebo for 7 days. Skeletal muscle NAD+ did not increase; other metabolites changed. Cycling was a standardized challenge.", None),
    "36638183": ("exposure", "5-month escalating NR exposure in monozygotic twins. Separate the uncontrolled and small placebo strata; the systemic metabolome and cellular readouts have distinct denominators.", None),
    "38871717": ("function", "90 people with PAD; 6-month NR vs placebo difference in 6-minute walking distance +17.6 m (one-sided 90% CI +1.8 to infinity). The third arm adds resveratrol.", None),
    "37159264": ("function", "Chronic kidney disease crossover; NR and CoQ10 in separate periods vs placebo. Peak oxygen uptake and total work did not differ; submaximal measures were separate.", None),
    "42009009": ("mixed-age hold", "12-week NR × exercise factorial trial included ages 10–40. Identify the adult-specific exercise-capacity contrast before accepting as adult evidence.", None),
    "29599478": ("exposure", "NR vs placebo in 6-week crossover periods. A separate paper from the same registry assessed plasma vesicles enriched for neuronal origin; this is a peripheral specimen.", None),
    "40459998": ("both", "1 g/day NR vs placebo in 26-week periods in Werner syndrome. Separate plasma NAD+, physical assessments and skin/cardiovascular endpoints.", None),
    "37994989": ("both", "Older adults with MCI; target 1 g/day NR for 10 weeks. Blood NAD+ increased; walking-speed changes within one group do not establish a between-arm benefit.", None),
    "29211728": ("exposure", "Eight healthy adults, escalating oral NR to 1 g twice daily; whole-blood PK over 24 h following day-nine dose. Single-arm exposure descriptions only.", None),
    "27721479": ("exposure", "Human 100/300/1000 mg single-dose sequence and separate n=1 kinetics. Keep pilot and mouse findings out of the group estimate.", None),
    "31278280": ("exposure", "100, 300 or 1000 mg/day NIAGEN vs placebo; whole blood at two weeks rose 22%, 51%, 142% relative to baseline; changes maintained through week 8. Not a head-to-head comparison with Qualia.", None),
}
new_papers = {
    # PMID, role: NCT (None = unresolved), population, arm and interval, outcome, next question
    "41357333": ("both","NCT04809974","Adults with long COVID","2000 mg/day NR vs placebo; placebo lead-in","NAD+ increased 2.6–3.1 fold in the initially active group at weeks 5–10. Between-arm fatigue severity did not differ (p=.59).","Check specimen, attrition and prespecified contrasts before extraction."),
    "39548320": ("exposure","NCT04990869","Adults with stable COPD","NR vs placebo for 6 weeks","Whole-blood NAD+ more than doubled on treatment in a secondary analysis.","Keep sputum IL-8, the primary endpoint, separate."),
    "41540253": ("exposure","NCT05517122","65 healthy participants across arms","NR, NMN, nicotinamide and placebo; 14 days","NR and NMN produced a sustained rise in circulatory NAD+; acute findings differed.","Separate the in vivo arms from ex vivo microbial experiments."),
    "38016950": ("exposure","NCT05344404","20 people with Parkinson disease","1500 mg NR twice daily vs placebo for 4 weeks","Whole-blood NAD+ rose as much as fivefold.","Extract the group estimate and interval; maximum is not mean."),
    "35235774": ("exposure","NCT03816020","30 treatment-naive people with early Parkinson disease","1 g/day NR or placebo for 30 days","Cerebral NAD measured with phosphorus MRS varied in response.","Identify the measured NAD pool; responder association cannot demonstrate mediation."),
    "42848371": ("context","NCT03568968","410 randomized adults with early Parkinson disease","500 mg NR twice daily vs placebo for 52 weeks","MDS-UPDRS composite favored placebo by 2.72 points (95% CI 0.47–4.98).","Disease-specific counterevidence; separate global composite from strength/fatigue."),
    "41502156": ("exposure","NCT03912220","Adults in experimental cutaneous nerve injury model","Oral NR vs placebo","No plasma NAD+ elevation; skin NAD+ rose slightly. Epidermal reinnervation at 90 days did not differ.","Recover dose and assay-specific interval; nerve regeneration differs from muscle strength recovery."),
    "39044608": ("exposure",None,"10 healthy volunteers","900 mg oral NR; baseline then 4 h","Brain NAD+ by proton MRS: 0.392 ± 0.058 mM before vs 0.458 ± 0.053 mM after.","Test-retest comparison without concurrent placebo; verify ages, dispersion definition and registry."),
    "41858901": ("exposure",None,"Six healthy individuals and six with Parkinson disease","1200 mg/day NR or NMN","Blood and cerebral NAD time courses; resolve the NR arm independently.","Confirm registration and separate NAD pool, compound, tissue and population before quantitation."),
    "42478598": ("exposure",None,"Adults with amnestic MCI; 42 completed","NR vs placebo for 12 weeks","Blood NAD+ doubled on NR; no improvement in primary cognition outcome.","NCT03482167 is a title/design match; confirm in full text before binding the registry."),
}


def main():
    old = read(HERE.parent/"roster.json")
    audit = read(HERE.parent/"source-audit.json")["records"]
    prior_other = read(HERE.parent/"screened-outside-roster.json")
    papers = {p["pmid"]:p for b in [*read(CACHE/"pubmed-batches.json"), *read(CACHE/"followup-pubmed.json")] for p in b["records"]}
    queue = []
    for row in old:
        k = row["pmid"]
        role, finding, url = roles.get(k, ("context",row["outcomes"]+" No oral NR arm in the prior intervention record.",None))
        product = ("Basis named, strength study dose differs from standard serving" if k=="35998039" else
                   "Basis named; compare dated label/dose" if k in ("29184669","36082508","42211736","32791973") else
                   "EH301 investigational combination; retail equivalence unresolved" if k=="30668199" else
                   "NR-containing arm; branded finished-product match unestablished" if k in roles else "different intervention")
        queue.append(dict(familyId="pmid:"+k,title=audit[k]["title"],pmid=k,nct=row["nct"],productMatch=product,
            priorRole=row["role"],proposedRole=role,population=row["population"],intervention=row["intervention"],
            finding=finding,issue=row["nextCheck"],sourceUrl=url or pm(k),registryUrl=reg(row["nct"]) if row["nct"] else row.get("sourceUrl"),
            sourceClass="journal article",recommendation="defer" if role=="mixed-age hold" else "context only" if role=="context" else "include"))
    for k,(role,nct,pop,arm,finding,issue) in new_papers.items():
        queue.append(dict(familyId="pmid:"+k,pmid=k,nct=nct,title=papers[k]["title"],productMatch="NR ingredient evidence; retail equivalence unestablished",priorRole="new",proposedRole=role,population=pop,intervention=arm,finding=finding,issue=issue,sourceUrl=pm(k),registryUrl=reg(nct) if nct else None,sourceClass="journal article",recommendation="context only" if role=="context" else "include"))
    receipts = read(HERE/"source-receipts.json")
    for name,nct,count,groups,pct in [("qualia-march","NCT06812416",25,"9 active / 16 placebo",74),
                                       ("qualia-may","NCT06505967",63,"28 active / 35 placebo",67)]:
        version = receipts[name]["versions"][-1]
        enrolled=receipts[nct]["projection"]["enrollment"]["count"]
        queue.append(dict(familyId="nct:"+nct,title=version["title"],pmid=None,nct=nct,priorRole="new",proposedRole="exposure",
            productMatch="Qualia NAD+ named; declared two-capsule active composition matches captured retail label; lot identity unresolved",
            population=f"{enrolled} registered enrolled; {count} in reported blood comparison ({groups})",
            intervention="2 capsules/day for 28 days vs placebo; 300 mg NR chloride with niacinamide, niacin, trans-resveratrol and other coingredients",
            finding=f"Whole-blood fingerstick NAD+ by LC-MS/MS; reported mean change from baseline +{pct}% on active vs +4% on placebo. Compare separately from symptom subgroups.",
            issue="Nonrandom systematic allocation. Reconcile participant flow, selection into analysis and protocol age/date against registry. No NR-only comparator.",
            sourceUrl=f"https://www.medrxiv.org/content/{version['doi']}v{version['version']}.full",registryUrl=reg(nct),
            sourceClass="preprint",recommendation="include"))
    for nct,note in [("NCT07132801","Three study formulations plus placebo, 76 enrolled; registry specifies 28-day dried-blood-spot NAD+. No results posted. Match edition before using any later report."),
                     ("NCT03635411","BES2T BET: grip and walking planned in older trauma patients; unknown status and no posted results.")]:
        p=receipts[nct]["projection"]
        queue.append(dict(familyId="nct:"+nct,title=p["title"],pmid=None,nct=nct,priorRole="new" if nct=="NCT07132801" else "prior hold outside 30",proposedRole="watch",
            productMatch="Qualia study editions unresolved" if nct=="NCT07132801" else "Basis named; trial edition unresolved",population="Healthy adults aged 35–75" if nct=="NCT07132801" else "Older trauma patients",
            intervention="Three Qualia formulations vs placebo" if nct=="NCT07132801" else "Basis vs placebo",finding=note,
            issue="Find a linked arm-level result before making an outcome claim.",sourceUrl=reg(nct),registryUrl=reg(nct),sourceClass="registration",recommendation="defer"))
    priorities = ["pmid:29184669","pmid:35998039","nct:NCT06812416","nct:NCT06505967","pmid:31278280","pmid:31412242","pmid:41357333","pmid:38871717","nct:NCT07132801","nct:NCT03635411","pmid:42848371"]
    queue.sort(key=lambda r: (priorities.index(r["familyId"]) if r["familyId"] in priorities else len(priorities), {"include":0,"defer":1,"context only":2}[r["recommendation"]], r["familyId"]))
    for i,r in enumerate(queue,1):
        r.update(rank=i, ownerStatus="pending_owner",ownerDecisionDate=None,ownerInstruction=None,
                 depth="full source/arm extraction" if r["recommendation"]=="include" else "registry or scope clarification" if r["recommendation"]=="defer" else "supporting context only")
    save(HERE/"queue.json",{"schemaVersion":"bks.trial-review-queue.v1-pilot","missionDate":"2026-12-02","rubricVersion":"adult-oral-nr.v1","families":queue})
    save(HERE/"owner-export.json",{"schemaVersion":"bks.trial-selection.v1-pilot","rubricVersion":"adult-oral-nr.v1","included":[],"deferred":[],"excluded":[],"pending":[r["familyId"] for r in queue]})
    save(HERE/"earlier-dispositions.json",[dict(r,scopeReview=({"30155270":"Retain Dellinger correction with primary.", "37810917":"Same registration, unresolved cohort/arm discrepancy; do not count again.","NCT03635411":"Re-captured; separate watch card in queue."}.get(r["id"],"Prior source-backed disposition applies to broader scope; registry-only status is not a result." if r["id"].startswith("NCT") else "Reassessed: no independent adult oral-NR intervention result."))) for r in prior_other])
    print(Counter(r["recommendation"] for r in queue))


if __name__ == "__main__":
    main()
