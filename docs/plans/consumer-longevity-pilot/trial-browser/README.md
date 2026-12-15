# Local trial Browser and service handoff

[Open Neo4j Browser](http://127.0.0.1:7491/browser/). Enter `bolt://127.0.0.1:7691`, username `neo4j`, and the characters after the slash in the [local login file](../../../../.scratch/trial-browser/neo4j-auth.txt). Select **Graph** after running a path query. Select a node to see its study, comparison, source URL, or location in the original report.

## What to explore

- **Decide what enters deep review.** The [owner queue](../first-screen/2026-12-02-oral-nr/REVIEW.md) contains 44 pending cards. It distinguishes the earlier 30-family injury screen from the broader oral NR review and gives the source, proposed role and unresolved issue for each. Only a recorded owner decision admits a family.
- **See what changed after the queue was frozen.** The independent follow-up traced eight more search records to seven families. Three merit a new owner review, one needs an analyte check, and three resolve to existing cards. For example, the original Methods confirms the registry identifier that card 32 left unresolved. These are visible through the final Browser query. [Follow-up with original sources](../first-screen/2026-12-02-oral-nr/frontier-review/README.md)
- **Open a result from a product.** Run the product/question example in [queries.cypher](queries.cypher) to reach the original cells for Dellinger's day-30 whole-blood NAD+ comparison, or to inspect what was available for the Qualia recovery question. Select a passage to see the specimen, header or source location recorded by the reader.
- **Open the source behind a finding.** The query below returns Jensen's five findings. Two distinct comparisons share Figure 3B. Select each finding and look at `contrast` to distinguish change after injury from a treatment comparison. [Study inspection](../trial-inspection/graph-design-2026-12-02/README.md) · [Reader results and evaluation](../trial-inspection/retrieval-design-2026-12-02/README.md)

```cypher
MATCH path = (:ReviewFamily {id:'pmid:35998039'})-[:HAS_WORKED_FINDING]->
             (:ReviewFinding)-[:LOCATED_AT]->(:ReviewLocator)
RETURN path LIMIT 10;
```

The local database holds a **review projection**. `HAS_STUDY_LEAD` means the study is worth checking for that product. `productMatch` describes the evidence available for the match. `HAS_REFERENCE` and `CITED_AT` record a bibliographic entry and its uses. None of these relationships establishes efficacy or owner approval. Canonical writes still require BKS admission and independent readback.

## Run and reproduce

From the BKS repository root on Windows, start Docker Desktop and run the following. The first command preserves an existing local login. For a fresh container, wait until the Browser login page opens before loading the review.

```powershell
.\docs\plans\consumer-longevity-pilot\trial-browser\start.ps1
python docs/plans/consumer-longevity-pilot/trial-browser/preview.py --queue
python docs/plans/consumer-longevity-pilot/trial-browser/preview.py --verify
```

Compose publishes HTTP and Bolt only on IPv4 loopback. The authenticated Community instance persists data in the Docker volume `bks-trial-browser_trial-data`. The named volume and the ignored login file go together. To pause the service, run `docker compose -f docs/plans/consumer-longevity-pilot/trial-browser/compose.yaml stop`. The same start command resumes it. The operator login permits edits in this local review database. Manual changes affect your local view; the input files retain the dated screening decisions. [Compose configuration](compose.yaml) · [Neo4j Docker secrets](https://neo4j.com/docs/operations-manual/current/docker/docker-compose-standalone/)

On December 2 the final projection contained 356 review nodes and 423 relationships, including 44 queued families, 7 follow-up records, 5 worked findings, 43 bibliography entries, 61 occurrence links, 5 reader questions and 23 distinct passage or cell witnesses. Before adding the follow-up, replaying the 348-node, 413-relationship projection preserved its counts. The seven final starter queries returned 6, 5, 25, 44, 13, 4 and 7 rows. An independent Edge session logged in and rendered the Jensen query as 5 paths, 10 nodes and 10 relationships. [Local Browser screenshot](../../../../.scratch/trial-browser/jensen-browser.png)

## Turning observed work into BKS interfaces

| Research action | Reusable BKS responsibility | Interface status and acceptance case |
| --- | --- | --- |
| Search PubMed and ClinicalTrials.gov and reconcile papers, preprints, registrations and corrections | Trial-source adapters and a versioned screening run | A registry continuation page omitted the total count. The repaired CLI and MCP reader returned all 30 records on that page. The proposed queue contract carries source version, study-family candidate, recommendation and owner decision independently. [Screening process](../first-screen/2026-12-02-oral-nr/PROCESS.md) · [Pagination replay](../first-screen/2026-12-02-oral-nr/pagination-replay.json) |
| Inspect a figure, cell or citation and reopen it later | Snapshot storage, text extraction, location and citation manifests | Offline Jensen rehearsal verifies 272 source spans and resolves 43 references. A runnable reference reader below exposes one action over HTTP and MCP. [Graph design and storage ownership](../trial-inspection/graph-design-2026-12-02/README.md) |
| Reach a finding from a product or return to the product from the source | Match the study arm and dated product, retrieve original evidence and preserve the comparison and gaps | Five offline reader examples exercise this contract. Measure performance separately on development questions, reserved paraphrases and reviewer-judged discovery. [Retrieval design](../trial-inspection/retrieval-design-2026-12-02/README.md) |
| Promote an owner-selected family | Hand an approved study scope to the versioned BKS intent, plan, admission and verification path | Canonical trial promotion remains a proposal. Require a verified original locator, stable identity on replay and a new version on correction. [Owner export](../first-screen/2026-12-02-oral-nr/owner-export.json) |

### A working interface for the same read

The [local reference reader](../../../../apps/executor/trial-reference-reader.mjs) resolves a bibliography entry within a specific report. The response includes the citing snapshot and ledger hashes, the cited work, corrections, the reviewer's classification and exact in-text occurrence paths. The pilot catalog contains Jensen. The HTTP and MCP adapters share this implementation. Both return explicit missing-report and missing-entry states.

To serve the fixture locally from the repository root:

```powershell
node apps/executor/trial-reference-preview.mjs http
```

Then open [Jensen reference 23](http://127.0.0.1:7492/v1/trial-reports/PMC9675477/references/B23). For MCP use `node apps/executor/trial-reference-preview.mjs mcp` as the stdio server and call `trial_reference_open` with `{"report":"PMC9675477","entry":"B23"}`. The local [agent skill](../../../../.agents/skills/biotech-trial-reference/SKILL.md) explains how to distinguish a cited method, a correction and a substantive trial. Run `node apps/executor/trial-reference-smoke.mjs` to exercise both transports, compare their responses and verify missing identifiers. This preview runs from local files. Hosted registration, deployment and the general-purpose trial promotion API are future work.
