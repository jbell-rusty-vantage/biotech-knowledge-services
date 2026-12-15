# Canonical Jensen trial fixture

[Open the canonical Neo4j Browser](http://127.0.0.1:7493/browser/) to explore five native results. The [lightweight GraphQL reader](http://127.0.0.1:7494/evidence) opens the three original panel passages. Use `bolt://127.0.0.1:7693`, username `neo4j`, and the password after the slash in the [ignored local login file](../../../../.scratch/canonical-jensen/neo4j-auth.txt). Choose a statement from [browser.cypher](browser.cypher). The trial-family decision remains pending. This is the accepted, explicitly scoped engineering fixture for Jensen (NCT03754842).

## What reached the graph

The first fixture applied 14 proposals under v2.3.0 and verified 57 effects. The same volume was migrated to v2.4.0, preserving that receipt. A separate signed admission added five native result records on four outcomes and verified 56 effects. Duplicate replay preserved 64 nodes and 190 relationships. Open the [tested muscle-result query](results-v2/muscle.cypher) to compare both Figure 3B contrasts and their evidence. [Native results, source proof and replay](results-v2/README.md) [Ingestion runbook](RUN.md) · [Release pin](../../../../schema/pinned/PIN.json) · [Local executor receipt summary](../../../../.scratch/canonical-jensen/summary.json)

The studied formulation is Basis as administered in this trial. The active component and the matched placebo carry the Methods passage that describes administration. The publication’s `REPORTS_ON` assertion provides source context for the authors’ between-arm and post-injury observations. Each panel read returns an immutable source hash, the original words and a selector into the captured article. The native result records also link directly to their publication through source-backed assertions. The blood treatment response, the muscle treatment comparison and the post-injury muscle change have separate identities. Figure 4D provides separate MVC and RFD records. The registry identifies strength as a secondary outcome in its captured version. This fixture does not establish equivalence to the current retail serving or historical prespecification of unclassified analyses. [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/#F3) · [Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/#F4)

## What each layer loads

| Layer | Scope in this run | Check |
| --- | --- | --- |
| Neo4j | Edition-applicable writer DDL for the whole pinned release. The dedicated database is populated only by the scoped fixture and operational records. | One `canonical-jensen-local` marker with release and DDL digests, 87 constraints, 393 online indexes, zero missing writer requirements. |
| Research agent | A manifest of 34 task, type, relationship, rule and enum cards across studies and evidence (D3), products (D6) and the provenance kernel (K). It contains card identities and digests. It explicitly names both the candidate result route and the publication-evidence route used here. | [Generate the agent context](agent-context.ps1). Inspect its [local output](../../../../.scratch/canonical-jensen/agent-context.json); use the BKS schema CLI or MCP to open individual cards and expand to other areas as the evidence requires. |
| Consumer reader | Six canonical output types, a single registered GraphQL operation, bounded traversals and HTTP on loopback. The service uses the verified pin and checks the database marker and DDL before returning data. | [Operation](http://127.0.0.1:7494/operation) · [Identity and size](http://127.0.0.1:7494/identity) · [Readiness](http://127.0.0.1:7494/readyz) · [GraphQL runbook and measurements](graphql/README.md) |

The earlier [trial review Browser](../trial-browser/README.md) on port 7491 contains the broader screening queue. Its review labels and counts belong to that separate database. The canonical fixture uses the released domain labels.

## Research feedback

Start each critique with a reader question, the source and its locator, and the behavior seen on a named release. Run the question through schema navigation, planning, admission and readback as far as the evidence allows. Keep missing observations in the evidence record. Route a missed existing card to navigation, an unsupported legal operation to the executor or projection, and a missing scientific distinction to the schema author.

Jensen exposed three vocabulary gaps. The v2.4.0 release supports undetermined outcome priority, undetermined analysis classification and change over time across arms. The [schema review](schema-review/README.md) records the original reproductions and promotion. Compare the [historical offline planner replay](schema-review/replay.json) with the [post-promotion native readback](results-v2/verification.json).

## Reproduce or pause locally

From the built Biotech Knowledge Services checkout with Docker Desktop running and the original Jensen captures available:

```powershell
$fixture = 'docs/plans/consumer-longevity-pilot/canonical-jensen'
& "$fixture/start.ps1"
& "$fixture/agent-context.ps1"
node "$fixture/install.mjs"
python "$fixture/prepare.py"
node "$fixture/admit.mjs"
& "$fixture/graphql/start.ps1"
python "$fixture/verify-source-read.py"
```

After the foundation fixture is in place, follow the [native result replay](results-v2/README.md) to populate its five results. Wait for Neo4j Browser to open before the first install on a fresh container. The last check uses only the public reader response and the original local article bytes. It reopens the two dose passages and all three panel locators and checks their byte-source identity, text offsets and figure IDs.

To release RAM while keeping the data volume, stop the reader and the canonical container:

```powershell
& "$fixture/graphql/start.ps1" -Stop
docker compose -f "$fixture/compose.yaml" stop
```

To resume an installed fixture, run the two start scripts. The GraphQL reader has a three-connection pool and 192 MiB V8 old-space cap. The canonical Neo4j container has a 1 GiB hard limit, 384 MiB maximum JVM heap and 192 MiB page cache. The older review container has its own lifetime. [Compose settings](compose.yaml)
