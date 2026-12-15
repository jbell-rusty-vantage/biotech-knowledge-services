"""Build the review from the roster, public source records and actual decision receipts."""
from collections import Counter
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))

rows = read("roster.json")
audit = read("source-audit.json")["records"]
receipts = read("decision-receipts.json")
search = read("search.json")
sensitivity = read("sensitivity.json")
cache = HERE.parents[3] / ".scratch/first-screen"
decisions = {
    "30155270": ("companion", "Correction to Dellinger. Link to the primary report."),
    "37810917": ("identity unresolved", "Same registration as the Spanish EH301 pilot but a different enrollment and four diet arms. Preserve the conflict and withhold a second family count."),
    "42111077": ("exclude", "Network meta-analysis. Route references to discovery."),
    "41850395": ("exclude", "Nonhuman cardiomyopathy intervention."),
    "33174130": ("exclude", "Mouse ALS intervention with ancillary human material. The intervention cohort is nonhuman."),
    "32455480": ("exclude", "Unrelated use of NRPT for a referral prioritization tool."),
    "30171076": ("exclude", "Gait training intervention with an unrelated acronym."),
    "33764864": ("exclude", "Hip-fracture surgery delay. NRPT refers to a delay category in an unrelated trauma study."),
    "NCT03635411": ("priority hold", "BES2T BET enrolled status unresolved. Target is older trauma patients with grip, six-minute walk and timed mobility outcomes. Search for results and clarify injury type before promotion."),
    "NCT04050358": ("exclude", "Withdrawn HIIT trial with zero actual enrollment."),
    "NCT04562831": ("watch", "NO-ALS parent. Verify publication and participant flow before inclusion."),
    "NCT05095571": ("linked watch", "NO-ALS extension. Track enrollment overlap with parent."),
    "NCT07917403": ("watch", "Knee osteoarthritis feasibility. Check whether any functional result eventually becomes available."),
    "NCT07024966": ("watch", "Exercise trial with added silybin. Attribution to two ingredients requires an identifiable contrast."),
    "NCT04342975": ("hold", "Completed postoperative acute kidney injury trial. A posted registry result was absent at capture."),
    "NCT07414212": ("watch", "ALS combination with acetylcysteine and riluzole. Multiple active interventions."),
    "NCT07579429": ("watch", "Hematology population. Verify exposure and results if reprioritized."),
    "NCT05886673": ("exclude", "Topical formulation and radiation dermatitis."),
}

labels = {
    "direct":"Direct evidence on strength recovery", "combination":"The same combination in other settings",
    "NR muscle/function":"NR in human muscle or functional testing", "injury model":"Human injury and exercise comparators",
    "PT component":"Pterostilbene as a component", "other precursor":"Other NAD precursors in muscle or function",
    "NR exposure":"NR dose, exposure and tolerability",
}
family = {r["pmid"]:r for r in rows}
registry = {r["nct"]:r for r in rows if r["nct"]}
assert len(family) == 30 and len(audit) == 30 and len(registry) == 24
assert all(i in family or i in decisions for i in search["pubmed"]["pmids"])
assert all(i in registry or i in decisions for i in search["registry"]["ids"])
assert all(i in family or i in decisions for s in sensitivity.values() for i in s["pmids"])
assert set(family) <= {k for k,v in receipts.items() if v.get("arm") == "openai-decisions"}
valid_count = sum(r.get("arm") == "openai-decisions" for r in receipts.values())
als_score = receipts["30668199"]["values"]["nrpt"]
enriched_score = receipts["30668199-registry"]["values"]["nrpt"]
correction = receipts["30155270"]["values"]
counts = Counter(r["role"] for r in rows)
lines = [
    "# Thirty trial families for the muscle-recovery assessment",
    "", "**First-layer vetting · December 2, 2026.** In older adults recovering from muscle injury, does nicotinamide riboside plus pterostilbene help strength return faster than placebo?",
    "", "**Jensen is the one direct published match found.** It reported no detectable benefit on strength at the measured visits. Estimating days to recovery requires a defined threshold or a suitable trajectory comparison. The other 29 families earn places by answering a named supporting question. These 30 families are pipeline recommendations from the original screen. John decides which families enter the broader mission after re-vetting. It does not establish efficacy or make the 30 estimates suitable for pooling. [Jensen Figure 4D](https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/#F4)",
    "", "**Read first:** Jensen for recovery, Dellinger for the combination in older adults, Dolopikou for acute torque, Lapatto for human satellite-cell measurements, and Mackey for the injury model that informed Jensen’s power calculation. At full depth examine negative results, reporting changes, overlapping cohorts and uncertainty alongside favorable findings. [Jensen](https://pubmed.ncbi.nlm.nih.gov/35998039/) · [Dellinger](https://pubmed.ncbi.nlm.nih.gov/29184669/) · [Dolopikou](https://pubmed.ncbi.nlm.nih.gov/30725213/) · [Lapatto](https://pubmed.ncbi.nlm.nih.gov/36638183/) · [Mackey](https://pubmed.ncbi.nlm.nih.gov/26936358/)",
    "", "## How the screen worked", "",
    "Three Codex scouts covered exact combination trials, human NR muscle/function trials, and injury models or component/precursor comparators. The focused combination search returned 13 PubMed records and 16 registry records. We screened all hits within those two searches. An injury-focused PubMed sensitivity search without a trial filter returned Jensen and one unrelated hip-fracture report. Additional searches by the BES2T identifier and acronym returned zero PubMed records. The wider supporting cohort was selected by citation chasing and targeted searches for distinct contributions. Those searches were purposive, so their yield is not a systematic-review denominator. [Search receipts](search.json) · [Sensitivity results](sensitivity.json)",
    "", "A published human intervention report and an identifiable contribution were required for a roster slot. Human experimental injury comparisons could enter the injury-model group without a randomized supplement. We screened the formulation, participants, injury or exercise exposure, placebo, functional outcome and timing separately. Findings in blood, cells, metabolism, symptoms and force have separate roles. Compound aliases were checked against primary sources. Research reports were grouped by registration, population, site, schedule and arms. Conflicting identities went on hold. Reviewers checked all 30 identifiers and found no duplicate registered trial in the selection. Twenty-four have a matched NCT, two have a Japanese registration and four have unresolved registry identification, including one with a UK ethics record.",
    "", "## Selected trials", "",
]
for role, heading in labels.items():
    lines += ["### " + heading + " · " + str(counts[role]), "",
              "| Study and original sources | Population and intervention | Outcome and next full-text check |","| --- | --- | --- |"]
    for r in rows:
        if r["role"] != role: continue
        p = audit[r["pmid"]]
        entry = "[" + p["title"].rstrip(".") + "](" + p["url"] + ")"
        if r["nct"]:
            entry += " · [" + r["nct"] + "](https://clinicaltrials.gov/study/" + r["nct"] + ")"
        elif r.get("sourceUrl"):
            entry += " · [" + r["sourceLabel"] + "](" + r["sourceUrl"] + ")"
        else:
            entry += " · Registry unresolved"
        lines.append("| " + " | ".join([entry,r["population"] + ". " + r["intervention"] + ".",r["outcomes"] + " " + r["nextCheck"]]) + " |")
    lines.append("")
lines += ["## The missing-evidence queue", "",
    "The highest-priority follow-up is BES2T BET. It planned an estimated 48 participants and included grip strength and walking as secondary outcomes. The registry showed unknown status and no posted results. Keep the trial visible when interpreting the evidence base. [BES2T BET registry](https://clinicaltrials.gov/study/NCT03635411)", "",
    "| Record outside the 30 | Disposition | Reason |", "| --- | --- | --- |"]
other = []
for id_, (action, why) in decisions.items():
    is_registry = id_.startswith("NCT")
    url = "https://clinicaltrials.gov/study/" + id_ if is_registry else "https://pubmed.ncbi.nlm.nih.gov/" + id_ + "/"
    item = {"id":id_,"url":url,"disposition":action,"reason":why}
    if is_registry:
        data = json.loads((cache / (id_ + ".json")).read_text(encoding="utf-8"))
        item.update(registryStatus=data["record"]["status"],hasPostedResults=data["record"]["hasResults"],receipt=data["source"])
    lines.append(f"| [{id_}]({url}) | {action} | {why} |")
    other.append(item)
(HERE / "screened-outside-roster.json").write_text(json.dumps(other,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
lines += ["", "Additional reserve if a contextual slot fails full-text vetting: a randomized head-to-head human comparison of NR, NMN, nicotinamide and placebo for blood exposure. [Christen et al.](https://pubmed.ncbi.nlm.nih.gov/41540253/)",
    "", "## Where the Decisions API changed the review", "",
    "The existing Knowledge Services CLI called OpenAI’s Decisions endpoint with the public title, publication types and abstract. Each record received three independent questions about original human intervention results, the exact combination, and direct applicability. Each selected paper received a successful model receipt. Seven additional PubMed records challenged the screen with corrections, animal work, an overlapping registration and acronym collisions. Two registry-only leads and a formulation-enriched ALS case tested what changes when registry evidence is visible. Scores are screening signals. They are not calibrated probabilities of clinical benefit. [Actual model receipts, input digests and token usage](decision-receipts.json) · [Exact predicates and replay script](run_screen.py)",
    "", f"- **EH301 required a formulation check.** The model assigned the combination {als_score:.2f} from the article alone and {enriched_score:.2f} after it saw the registry’s chemical names. At a nominal 0.5 threshold, either pass would have missed the combination in this run. We retained the ALS trial after checking the investigational product’s documented ingredients. A related diet paper uses the same registry number yet reports 40 people and four arms against the original report’s 32 and two arms. Its independent cohort status remains open. [Chemical identity](https://pubmed.ncbi.nlm.nih.gov/35652455/) · [Original registration](https://clinicaltrials.gov/study/NCT03489200) · [Diet report](https://pubmed.ncbi.nlm.nih.gov/37810917/)",
    f"- **A correction is a document in a family.** The Dellinger correction scored {correction['nrpt']:.2f} for the combination and {correction['human_results']:g} for original human results. Linking it preserves the correction while keeping one family slot. [Correction](https://pubmed.ncbi.nlm.nih.gov/30155270/)",
    f"- **A provider failure stays visible.** The Decisions adapter returned a schema error for the preclinical ALS control during the first pass. Source review established the animal intervention and recorded the exclusion. Across {len(receipts)} distinct inputs, {valid_count} have validated provider receipts and {len(receipts)-valid_count} have a documented error. [Animal report](https://pubmed.ncbi.nlm.nih.gov/33174130/)",
    "", "## From screening to full assessment", "",
    "Start with the direct trial. Match registered and reported strength outcomes, extract baseline strength and trajectories by knee angle and arm, and appraise uncertainty, missing measurements and risk of bias. Build independent supporting assessments by trial role. Teach the methods and verify claims using the [Jensen lesson](../trial-inspection/proposal/JENSEN-LESSON.md) and [claim register](../trial-inspection/proposal/JENSEN-CLAIMS.md). Store each family’s first unresolved check as a work item. If full text changes eligibility, record the reason and substitute from the reserve in the same role where possible.",
    "", "This pass ran through the Codex harness and the existing Decisions CLI. The read-only tools use NCBI E-utilities and ClinicalTrials.gov API v2 and expose independently loadable MCP scopes and skills. The saved Eve contract configures a separate model, instructions, skills and connections for each role. Its hosted HTTPS provider and decision connections are staged dependencies. [Provider tools and local setup](../../../../docs/trial-source-tools.md) · [Source audit](source-audit.json) · [Machine-readable roster](roster.json)",
]
(HERE / "REVIEW.md").write_text("\n".join(lines)+"\n",encoding="utf-8")

