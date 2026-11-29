# Ten answers with paired source checks

<a id="start"></a>

The Codex review retained the ten correct local graph answers and restored the qualifying evidence missing from three single-row responses. It combined ten frozen graph reads with document lookups. The trace identifies which source supplied each side, and checks each cited passage against the archived source bytes. [Per-answer evidence and deltas](qualified-answers.jsonl) · [Original scorecard](SCORE-EVIDENCE.md#start)

| Domain | Correct answer | Exact page and row or source section | Competing evidence, fixed graph → Codex | Appropriate abstention | False merges | Unsupported benefit |
|---|---:|---:|---:|---:|---:|---:|
| Supplements | 6/6 | 6/6 | 0/2 → 2/2 | 1/1 | 0/6 | 0/6 |
| Diagnostics | 4/4 | 4/4 | 0/1 → 1/1 | No designated case | 0/4 | 0/4 |

| Case | Answer returned to the reader | Evidence checked |
|---|---|---|
| Q01 Qualia | The L202 label lists 1,400 mg of fisetin per serving of six capsules. | [NIH label 320866, first active row](https://api.ods.od.nih.gov/dsld/v9/label/320866) |
| Q02 Qualia | The seller claims senescent-cell elimination. The single-arm study reported no significant change in any of its four primary inflammatory biomarkers. The study does not establish cell clearance. | Graph returned the [primary result](https://doi.org/10.3390/ijms27104406). Codex located the [product benefit claim](https://www.qualialife.com/shop/qualia-senolytic). |
| Q03 Timeline | Example 2 describes a 250 mg urolithin A fill and gelatin shell. Example 3 identifies that formulation as its investigational capsule. | Graph returned the Example 2 table. Codex verified the trial-treatment cross-reference in [patent Example 3](https://patents.google.com/patent/US11969408B2/en). |
| Q04 Timeline | The trial used a gelatin shell. The retail listing gives two vegan softgels for 500 mg. Their active doses are compatible, but commercial manufacture using the patent formulation remains unverified. | Graph returned the [retail direction](https://www.timeline.com/products/mitopure-softgels-vegan) and no commercial link in this graph. The review joined the Q03 table and checked the [patent trial-treatment passage](https://patents.google.com/patent/US11969408B2/en). |
| Q05 Niagen | The selected Tru Niagen V12.3 label lists 300 mg of nicotinamide riboside chloride per capsule. | [NIH label 323170, first active row](https://api.ods.od.nih.gov/dsld/v9/label/323170) |
| Q06 Elysium | Two Basis vegetarian capsules contain 50 mg pterostilbene and 250 mg nicotinamide riboside chloride. | [Basis supplement facts, serving and active rows](https://www.elysiumhealth.com/pages/basis-supplement-facts) |
| Q07 TruDiagnostic | The page 16 HbA1c row suggests ALA, berberine or dihydroberberine. Page 15 uses the same words for fasting glucose. The named HbA1c row establishes what the vendor suggested. Dose and individual benefit remain unknown. | Graph returned page 16. Codex verified the passage under each row's Recommendations heading on [PDF page 15](https://cdn.prod.website-files.com/6690e254f4f07d1a469bb330/6ad6525c5a93cd6e9b474de3_Advanced-TruAge-Xtra-Sample.pdf#page=15) and [PDF page 16](https://cdn.prod.website-files.com/6690e254f4f07d1a469bb330/6ad6525c5a93cd6e9b474de3_Advanced-TruAge-Xtra-Sample.pdf#page=16). |
| Q08 Generation Lab | SystemAge infers biological ages from blood DNA methylation. The commercial model version remains unknown. | [SystemAge test, organ-system output](https://www.generationlab.com/the-systemage-test) |
| Q09 InsideTracker | The US Ultimate plan explicitly includes ApoB in its advertised panel. | [InsideTracker Ultimate plan, panel description](https://info.insidetracker.com/blood-test) |
| Q10 GlycanAge | Page 4 compares the sample's immune-system health with age peers. This age is inferred from the glycan profile. | [Female sample, page 4 age panel](https://glycanage.com/personal-report-female.pdf#page=4) |

**Provenance and limits.** The offline replay checks the frozen graph response fingerprint, each graph locator ID and the hash of each captured source and extracted text. The two PDFs are additionally reopened to verify page-local evidence. The 15 locator checks are case-specific uses and include reuse of the patent. Q02's contrasting claims use different endpoints, Q04 tests transfer between editions, and Q07 distinguishes identically worded report rows. The visible fixed questions were graded retrospectively. The three improvements measure this Codex review with supplied evidence. They do not establish autonomous retrieval performance. The review issued zero graph mutations and zero paid calls. From BKS, run `python -B docs/plans/consumer-longevity-pilot/eve/qualify-answers.py` with the archived inputs present. [Replay script](qualify-answers.py) · [Original input fingerprints](score-inputs.json)
