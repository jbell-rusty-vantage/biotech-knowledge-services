# Canonical Jensen fixture run

This fixture opens a local Neo4j Community database at [Neo4j Browser](http://127.0.0.1:7493/browser/), Bolt `bolt://127.0.0.1:7693`. The Compose project `bks-canonical-jensen` persists the database in its own named volume. Neo4j has a 1 GiB container limit, 384 MiB maximum Java heap, and 192 MiB page cache. The local login is stored under the ignored repository path `.scratch/canonical-jensen/neo4j-auth.txt` in the form `neo4j/<password>`.

## Reproduce from the BKS root

The built BKS workspace packages and the retained, hash-matching Jensen JATS XML and ClinicalTrials.gov JSON are prerequisites. The [fixture manifest](../trial-inspection/graph-design-2026-12-02/jensen.json) records both source URIs and exact SHA-256 digests. Put the two original files under `.scratch/trial-inspection/NCT03754842-<capture>/article.xml` and `registry.json` when restoring the custody material to another checkout.

```powershell
.\docs\plans\consumer-longevity-pilot\canonical-jensen\start.ps1
node docs/plans/consumer-longevity-pilot/canonical-jensen/install.mjs
python docs/plans/consumer-longevity-pilot/canonical-jensen/prepare.py
node docs/plans/consumer-longevity-pilot/canonical-jensen/admit.mjs
node docs/plans/consumer-longevity-pilot/canonical-jensen/readback.mjs
```

Wait for the Neo4j login page before running the installer on a fresh volume. The installer verifies the pinned writer schema, applies Community DDL through the BKS installer functions, and verifies the release and DDL digests and every required writer DDL name. The current pin is `biotech-schema-v2.4.0`. The expected local installation tag is `canonical-jensen-local`. The runner uses port 7693 and the dedicated login.

The writer runs as a short-lived process using the BKS HTTP handlers in process. On a fresh graph it checks every proposal, obtains a locally signed development admission witness and applies under the production writer's marker and signature checks. The fixture uses the memory grant authority for local admission. Immediate replay under the same plan and effect key returned `duplicate`. An independent invocation recovered the applied receipt and verified all effects again. Private plan, submission, receipt, effect pages and readback live in `.scratch/canonical-jensen/`. The current runner retains plan custody there for fresh installations. Keep the volume, login and custody files together across restarts.

## Upgrade an existing Jensen v2.3.0 volume

Keep the original volume, local login and ignored receipt custody in place. Run the migration with the new repository pin and rebuilt workspace available. Pause other canonical writers until the before-and-after comparison completes.

```powershell
$fixture = 'docs/plans/consumer-longevity-pilot/canonical-jensen'
node "$fixture/migrate.mjs"
node "$fixture/install.mjs"
node "$fixture/admit.mjs"
node "$fixture/readback.mjs"
& "$fixture/agent-context.ps1"
& "$fixture/graphql/start.ps1" -Restart
python "$fixture/verify-source-read.py"
```

The migration checks the declared minor-additive parent, compares both release DDL documents apart from the release ID and schema digest, and checks the installed constraint and index names. It exports the loopback database to local custody, appends the current marker under the BKS write fence, and independently exports again. The [migration proof](../../../../.scratch/canonical-jensen/migration-v2.4.0/parity.json) records both export digests. Subsequent runs verify the captured transition and current marker. The stored exports describe the graph at migration time.

| Migration check | Verified on the Jensen volume |
| --- | --- |
| Physical DDL | All 623 manifest statements and the remaining operational DDL metadata matched. The physical schema digest before and after was `sha256:a8acc2ed5ef3b3617e30f3c7ccd6457f2f41395fab87f64ba09ba19f05bf7133`. The database had 87 constraints and 393 online indexes. |
| Content and markers | All 38 original nodes remained. The writer fence lock sequence advanced by one. All other original properties and all 90 relationship export rows matched. One v2.4.0 release marker brought the count to 39 nodes before the new results submission. |
| Receipt recovery | The executor recovered the original v2.3.0 admission and verified all 57 effects across two pages. At migration the graph stayed at 39 nodes and 90 relationships across recovery. After the separate v2.4.0 result admission, the same original receipt passed again at 64 nodes and 190 relationships. [Latest recovery receipt summary](../../../../.scratch/canonical-jensen/recovery.biotech-schema-v2.4.0.json) |
| Agent handoff and reader | The regenerated workspace selected 34 cards, including AnalysisKind, OutcomePriority and ComparisonKind. The loopback GraphQL reader resolved two dose passages and all three original panel selectors. The three source-context query plans used zero scan operators. |

For a fresh installation, prepare the original source fixture under the active pin in a fresh custody directory paired to the new volume. On the existing volume, `prepare.py` reconstructs the reviewed source content and checks the original signed-submission input hash. It preserves those submitted bytes. The independent v2.4.0 result admission uses `admit.mjs --results`, effect key `canonical-jensen-results-v2`, and the separate `.scratch/canonical-jensen/results-v2/` directory.

## Original v2.3.0 fixture observations

| Check | Observed |
| --- | --- |
| Local admission and apply | All 14 proposals admitted and applied. The study, DOI, NCT, two study arms, trial formulation, registered outcome and source evidence are available by stable identity. |
| Effect verification | 57 effects checked in two pages, zero failures. |
| Duplicate replay | 38 nodes and 90 relationships before and after. A later fresh process independently verified the applied receipt and the same counts. |
| Source-level readback | Starting at `hu:product:elysium-basis` reaches the trial-specific variant, the administered component and its verbatim dose, the active and placebo arms, study `hu:study:nct03754842`, report `hu:publication:pmid-35998039`, and the three original panel-linked result passages. All three returned exact source text and the verified article digest. |
| Registration | The observed registry version records quadriceps strength as secondary. The sponsor/responsible party in the registry is University of Aarhus. The paper reports its own observed dose and findings. |
| Held classifications | Zero formal `StudyResult` nodes. Each requires an analysis classification, and the inspected sources do not establish an allowed value for the panel-level contrasts. The registry labels strength secondary, but does not settle prospective designation of the paper's specific analyses. The chemistry outcomes also lack a verified declared priority. |

The quotation locators for panels 3A, 3B and 4D select the Results text referring to the figures, with the panel, original URL, element XPath, exact quote and offsets within the element. They are `CONTEXT` evidence on the `REPORTS_ON` assertion. The independent read checks the active product dose, comparator, panel identities, source hash and exact quotes. The 3B quote itself distinguishes post-injury change from the supplement comparison. Current retail-edition equivalence and owner admission for the larger mission remain open.

[Primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/) · [Registry](https://clinicaltrials.gov/study/NCT03754842) · [Canonical readback](readback.mjs)
