# Consumer longevity evidence pilot

<a id="start"></a>

All eight companies reached source-backed local graph readback. The graph can answer which formulation was studied, which outcome changed, and which report row prompted a recommendation. It reproduced ten fixed answers after an independent restore. **The remaining product gap is autonomous ingestion.** Eve researched all eight companies using real direct providers. Its eight proposed graph intents failed the executor's input contract before admission. Codex prepared the intents that produced the verified graph. [Eight company dossiers](dossiers/README.md#start) · [Eve missions](eve/README.md#start) · [Published private coverage snapshot](https://belllabs-biotech-coverage.johnoverton743.chatgpt.site)

## What the two features can answer

<a id="evidence"></a>

**Supplement recommendation.** The Qualia Senolytic L202 label attributes the dosing directions to historical operator Neurohacker Collective LLC. Its six-capsule serving declares nine active lines, including 1,400 mg fisetin. The branded human study identifies the nine ingredients and amounts in its intervention description, and connects the named intervention, arm, investigators and registered study to the reported outcomes. Seventy-one people enrolled and 53 contributed paired samples. The four primary inflammatory biomarkers showed no significant change at day seven. Exploratory changes in a single-arm study cannot establish clinical benefit. The study calls the milk-thistle material fruit while L202 calls it seed. The product family link is supported and lot equivalence remains unresolved. [Label](https://dsld.od.nih.gov/label/320866) · [Study, methods §4.4 and results](https://www.mdpi.com/1422-0067/27/10/4406) · [Qualia dossier](dossiers/qualia.md#start)

**Diagnostic recommendation.** TruDiagnostic's archived Advanced TruAge example uses DNA methylation to infer an HbA1c-related output. The vendor lists berberine among the options in the HbA1c block on page 16. The same wording occurs in the fasting-glucose block on page 15. Anchoring the assertion to the page, row, source hash and text offsets identifies chunk 14, span [16270, 16331). Entity → chunk and assertion → adjudication → page both resolved. A mismatched snapshot returned zero rows. KS independently signed the vendor attribution and judged the evidence insufficient for the claim that the recommendation improves a patient's outcome. [TruDiagnostic dossier](dossiers/trudiagnostic.md#start) · [Signed evaluation](retrieval/ks-source-judgment.json) · [Two-way graph readback](navigation/dxr04-readback.json)

**How the urolithin A was incorporated.** Amazentis patent Example 2 places 250 mg urolithin A with lecithin, medium-chain triglycerides and glycerol monostearate into an 830 mg fill enclosed by a 270 mg shell containing gelatin. Example 3 refers back to this 1,100 mg study capsule. The graph returned the investigational component, its administered material, dosage form and the original table locator. The current Mitopure edition is sold as vegan with 500 mg per two softgels. The retail query found no source assigning that gelatin shell to it. The lot, commercial manufacturing process and commercial use of the patent example remain undisclosed. [Patent, Examples 2 and 3](https://patents.google.com/patent/US11969408B2/en) · [Timeline dossier and retail source](dossiers/timeline.md#start) · [Edition-specific answers](eve/QUALIFIED-ANSWERS.md#start)

The first KS formulation review qualified the Example 3 linkage because the selected passage omitted its heading. A second signed review with the investigational-product heading supported the example, study linkage and retail description. Both reviews rejected assigning gelatin to the vegan edition. [Signed formulation review, initial and corrected excerpts](retrieval/ks-formulation-judgment.json)

**Across the cohort.** Controlled trials support changes in blood NAD+ with NR alone and with the NR/pterostilbene combination. They do not establish longer life. Urolithin A trials reported mixed functional results, including missed primary endpoints. None of the four selected diagnostic editions supplied controlled evidence that following the report recommendation improves health. The dossier index maps specimen, assay, inferred output, interpretation and missing disclosures for each test. The catalog records 125 observed offers or plan entries and 891 ingredient, panel, role or candidate rows. A subscription plan, an add-on and a candidate CpG each retain their own scope. For example, the SystemAge animation contains 460 distinct CpG candidates, while the public directory explicitly maps 74 example loci. Production membership and coefficients remain unknown. No pooled efficacy estimate is defensible across these exposures, populations and endpoints. [Supplement and diagnostic synthesis](dossiers/README.md#start) · [Catalog](dossiers/offers.csv) · [Member inventory](dossiers/members.csv) · [Diagnostic facets and uncovered modalities](navigation/diagnostic-facets.json)

## Which changes helped

<a id="scores"></a>

| Cases and outcome | Before | After | Decision |
|---|---:|---:|---|
| Supplement development, required cards in top ten | 7/27 lexical, 5/27 structured | 20/27 guided | The route joins a product or measured outcome to study applicability. Both previously empty prompts recovered targets. |
| Diagnostic development, same measure | 16/27 lexical, 14/27 structured | 20/27 guided | Keep the guided route available for these features. |
| Supplement held-out, three prompts | 1/11 lexical | 1/11 guided | The development gain did not transfer. |
| Diagnostic held-out, three prompts | 4/10 lexical | 8/10 guided | Mean paired recall gain across all six held-out prompts was 0.2083, with a case-bootstrap interval of 0.0417–0.4306. |
| Supplement answers, original Eve → fixed graph → Codex with competing sources | 6/6 | 6/6 → 6/6 | Appropriate abstention on a retail manufacturing link in all three arms. |
| Diagnostic answers, same arms | 2/4 | 4/4 → 4/4 | Exact page and row or panel on the two paginated questions rose from 0/2 to 2/2. |
| Competing claims or passages explicitly surfaced | 2/3 original Eve | 0/3 fixed graph → 3/3 Codex | Return qualifying passages with an exact answer. Fifteen case-specific locator checks support the corrected arm. |

The ten answer cases were graded retrospectively against visible criteria. The six separately frozen questions test navigation. A held-out answer-quality claim would require a different test. We observed zero false merges and zero unsupported benefit claims in each ten-answer arm. Read precision and coverage of contrary evidence moved in different directions. [Frozen navigation results](held-out-results.json) · [Original and fixed answers by domain](eve/SCORE-EVIDENCE.md#start) · [Separate Codex answers with both sides](eve/QUALIFIED-ANSWERS.md#start)

| Failure | Changed behavior and replay | Remaining limit |
|---|---|---|
| Unrouted product–study and report–assay joins | BKS added one opt-in consumer route across preflight, retrieval and intent. On 16 development prompts macro recall rose from 0.4271 lexical to 0.7292. | Four of six held-out prompts found any target. Global lexical stays the default. [Route replay](navigation/development.json) |
| Managed schema search missed relevant cards | Same scoped pool, hybrid macro recall rose from 0.4219 to 0.5313. Any-target hits rose from 14/16 to 15/16. | Exact identity fell from 0.50 to 0.25. Hybrid also consumed more discovery tokens. [Index and fallback results](retrieval/README.md#replay) |
| Role selected plausible evidence without looking up the row | A contracted Sonnet reviewer called the new KS search tool and recovered page 16 at rank one. Lexical, vector and hybrid each ranked the expected evidence first on 4/4 fixture queries. | No measured vector advantage on this fixture. The changed tool and instruction were tested together. [Role proof](eve/README.md#start) · [Retrieval results](retrieval/evidence-result.json) |
| Short single-row answers omitted relevant competing claims | Codex combined frozen graph reads with verified captured passages for Q02, Q04 and Q07. | Manual fixed-case improvement, with autonomous generalization still unmeasured. [Per-answer changes](eve/qualified-answers.jsonl) |
| Bounded choices could select the wrong card | Direct Jev, OpenAI Decisions and Sol each received the same 19 inputs and scored 8/8 downstream choices. Their development macro recalls were 0.6927, 0.5781 and 0.7135 respectively. | All remained below the deterministic guided route. No decision-arm effects were applied. [Correct predicates, cold and warm latency, usage](navigation/decision-summary.json) |

The four-document evidence inventory covers a 21-page report, an uncontrolled case series, a ten-page observational study and a native HTML vendor case. Across nine source questions, first-ranked locator recovery was 3/9 for body search, 6/9 for entity search and 8/9 for reviewer summaries. Six participants' values in the case-series table resolve a reversal in the paper's narrative. The annotated comparisons use in-sample summaries. [Document inventory and page coordinates](retrieval/document-inventory.json) · [Per-question traces and controls](retrieval/document-traces.jsonl) · [Navigation commands and read comparison](navigation/README.md#start)

## Graph custody, repeatability and spend

<a id="custody"></a>

The named local pilot used BKS v2.3.0 and graph revision 31. Its frozen export contains 611 nodes, 1,400 relationships, 393 indexes and 87 constraints. Source checks resolved 139 locators against 23 immutable snapshots. The entity inventory counted 185 distinct typed subjects, 179 with direct source proof and two with linked adjudication. No entity earned the coverage Site's held-out retrieval stage. The inventory and counts use different units from the 818 verified write effects. [Pinned release, fingerprint and graph digest](pilot-summary.json) · [Per-batch intents, plans and effects](graph-proof.json)

Against the session targets, the graph contains eight companies, five supplement variants, thirteen materials or compounds, four test editions, eleven people, 108 metrics, two human cases, nine other studies and 23 source assets. Two identifiable algorithm versions reached the graph against a target of three to eight. Diagnostic modality families were mapped in the dossiers, but the ledger lacks a verified count of canonical modality identities. Only one supplement variant has direct sourced-stage proof under the Site's strict subject-level rule. Those gaps remain visible in coverage. [Measurement and inference by test](dossiers/README.md#facets) · [Coverage by stage](https://belllabs-biotech-coverage.johnoverton743.chatgpt.site)

Every company had an original Eve draft rejected before planning, so these drafts have no per-proposal disposition and contributed zero verified effects. The 29 corrected curator batches admitted and applied 162 proposals with 768 verified effects. The TruDiagnostic chunk projection and adjudication added 47 and three verified effects, respectively. The dedicated panel batches included 101 sourced rows and held 13 ambiguous or conditional candidates outside those intents. Replaying all 29 curator batches on the same instance returned 29 duplicate outcomes. Before and after, the full exported node and relationship files were byte-identical. Two independent local restores passed all 17 checks. All ten Community answers reproduced down to row identity, and on Enterprise the typed, catalog and authored routes recovered the same locator twice with a database-enforced read-only principal. [Duplicate ledger](batch-replay.json) · [Counts by company](pilot-summary.json) · [Enterprise comparison](navigation/enterprise-comparison.json)

The ledger combines direct Eve model calls, embeddings, the KS judge and auditor, and all three decision arms. Raw model responses, graph data, signed receipts and local credentials remain in ignored pilot storage. The JSONL index links each comparable question and bounded decision to the detailed arm record. Null fields mean unavailable or inapplicable, while zero incremental API cost is recorded explicitly for deterministic reads. Managed search charges, the parser, infrastructure and the Codex subscription have no run-level billing receipt. [Combined estimated spend and managed usage](pilot-summary.json) · [Question and decision index](pilot-traces.jsonl) · [Eve role usage and mission caps](eve/mission-results.json) · [Per-model calls](eve/model-calls.jsonl)

The provider-usage estimate was **$0.956407** across the entire pilot, including both formulation-review attempts. OpenAI accounted for $0.649840, Anthropic $0.305622 and Jev $0.000945. Allocating that shared spend across the ten correct fixed answers gives $0.09564 per answer, or $0.00117 per verified effect if allocated across the 818 effects instead. These are alternative allocations of the same experiment cost. Repeating a fixed local answer had zero incremental model spend. Eve's own cost per verified write is undefined because it produced zero. The managed store recorded 690,751 bytes with a one-day expiry and 26 logical searches. Its storage estimate before any free allowance is $0.0000691 per billable day. [Role and embedding costs](retrieval/usage.json) · [Both formulation review attempts](retrieval/ks-formulation-judgment.json) · [Bounded decision comparisons](navigation/decision-summary.json)

### Replay from the owning BKS checkout

<a id="replay"></a>

The frozen dataset is in the ignored directory `.scratch/consumer-longevity-pilot/final-export`. The retained original, Community restore and Enterprise restore listen on loopback Bolt ports 17687, 17688 and 17689, respectively. The separate local KS verification component listens on port 15437. Use the existing captures for exact replay. Fetching vendor pages again can create different editions. The following commands verify custody, recover the ten answers from the original loopback graph, compare the retained restore, and reassemble the scrubbed ledgers.

```powershell
$runDir = '.scratch/consumer-longevity-pilot'
$pilotDir = 'docs/plans/consumer-longevity-pilot'
node scripts/migration/verify-restore.mjs --export "$runDir/final-export" --export-only
node "$pilotDir/readback.mjs"
node "$pilotDir/readback.mjs" --restore
python -B "$pilotDir/finish.py"
python -B "$pilotDir/eve/qualify-answers.py"
```

For a fresh restore, start an empty local Neo4j 5.26 instance on a separate loopback port, using its own named volume and password. Set the port and secret to that new target. The commands below use the tested Community binding on 127.0.0.2:17688 when it is available for a new empty instance. The restore refuses an occupied database. Retain the existing pilot and both verified restores.

```powershell
$env:BKS_RESTORE_URI = 'bolt://127.0.0.2:17688'
$env:BKS_RESTORE_USERNAME = 'neo4j'
$env:BKS_RESTORE_DATABASE = 'neo4j'
$env:BKS_RESTORE_PASSWORD = [IO.File]::ReadAllText((Resolve-Path "$runDir/local-graph.password")).Trim()
node scripts/migration/restore-graph.mjs --export "$runDir/final-export" --label independent-pilot
$restoreDir = Get-ChildItem "$runDir/final-export/restores" -Directory -Filter '*-independent-pilot' | Sort-Object Name -Descending | Select-Object -First 1
node scripts/migration/verify-restore.mjs --export "$runDir/final-export" --restore $restoreDir.FullName
```

For same-instance duplicate replay, run the loopback executor against the named pilot volume, then run `python -B docs/plans/consumer-longevity-pilot/replay_batches.py`. The original plan references and effect keys are retained in ignored custody. The dossier, Eve and retrieval reports provide their capture, role and index replay commands. [Executor fixture](local-executor.mjs) · [Curator and verification client](apply_local.py) · [Read definitions](readback.mjs) · [Offline reconciliation](finish.py)

**Software verification.** BKS built successfully, release and catalog parity passed, the full test run recorded 420 passes and 91 skips, and the focused projection tests passed 2/2. KS built and typechecked. Its first aggregate test run recorded 2,935 passes, a five-second host-import timeout and a missing local database setting for two integration cases. The affected files subsequently passed 23/23 serially and 2/2 on fresh disposable databases. The Windows aggregate verification command still stops on working-copy line endings. Strict formatting passed independently on all 1,269 canonical committed inputs. These local checks complement the eight-company evidence replay.

**Next experiment.** Give the Eve writer the executor's released intent builder and one source-verified row, then run it on two unseen editions, including a misleading near-match. Score first-attempt parse, admission, recovered source span, false acceptance and paid cost per independently verified effect. Require an explicit abstention on the near-match. This directly tests the eight original parse failures before expanding the cohort.
