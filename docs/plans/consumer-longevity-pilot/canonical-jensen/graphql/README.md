# Local Jensen GraphQL reader

[Open Jensen evidence](http://127.0.0.1:7494/evidence). The GraphQL read returns the Basis formulation used in NCT03754842, the NRPT and matched-placebo arms with their administered-material descriptions, and the publication passages for Figures 3A, 3B and 4D. Each passage has its original exact text, panel selector, source URI and captured article hash. The panels supply context for the paper's report of this trial. Structured numerical result extraction and equivalence to a current retail serving remain open.

## Which schema runs

The reader uses the existing `loadConsumerSourceSdl` loader to verify the complete repository pin. It selects published fields on six canonical types: ProductVariant, StudyArm, InterventionComponent, SourceLocator, SourceSnapshot and Source. It keeps their Neo4j labels, property types and relationship directions, omits unused interfaces and edge-property projections, then calls the existing product `buildExecutable` once. The narrowly scoped root queries follow additional canonical graph types, including Product, Study, Publication and Assertion. They anchor this fixture by stable study, product and publication UIDs. [Projection and load path](../../../../../apps/graphql-api/local-jensen/projection.mjs) · [Root traversals](../../../../../apps/graphql-api/local-jensen/roots.graphql)

The server requires the installed `canonical-jensen-local` marker, the exact release and DDL digests and the applicable canonical index and constraint checks. It checks readiness on demand and shares the cached result for 2.5 seconds. This deployment accepts only the registered Jensen document or its digest. The library also generates three ordinary list roots because its 7.6.3 authorization validator requires read inputs on the three custom-query return types. Submitting an ordinary list query is rejected at HTTP admission. All readers receive PUBLIC data. The dedicated Community database uses its local operator credential; scope is enforced by the loopback bind, fixed persisted document, bounded Cypher and visibility predicates. This setup targets a dedicated local fixture. [Ready check](http://127.0.0.1:7494/readyz) · [Schema identity](http://127.0.0.1:7494/identity) · [Operation document and digest](http://127.0.0.1:7494/operation)

## Memory and query behavior

The server uses one Node process with a 192 MiB V8 old-space limit and a three-connection driver pool. The existing Neo4j GraphQL 7.6.3 builder excludes all five generated deprecated field families. This profile explicitly disables subscriptions, has no subscription transport or CDC polling, builds no mutation or aggregate root, restricts sorting and filtering, and applies limits to reads. The release bytes and full source SDL are dropped from application state after schema construction. Under v2.4.0 the printed executable is 15,703 bytes versus 672,324 bytes for the checked-in broader consumer executable (97.7% smaller). That comparison measures schema bytes. [Neo4j GraphQL optimization](https://neo4j.com/docs/graphql/current/optimization/) · [Neo4j subscription configuration](https://neo4j.com/docs/graphql/current/subscriptions/getting-started/) · [Bounded queries](https://neo4j.com/docs/graphql/current/security/avoid-unbounded-queries/)

A local v2.4.0 restart took 7.065 seconds to initialize the request handlers, including a 232 ms library schema build. During verification Node RSS was 141.7 MiB and process peak RSS was 242.5 MiB. RSS includes native code and buffers in addition to the V8 heap. Five sequential warm HTTP reads took 14.7–16.5 ms. These are single-workstation observations of the Node process. Neo4j classified all three static root bodies as reads and reported zero scan operators. [v2.4.0 verification](verification-v2.4.0.json) · [v2.4.0 EXPLAIN plans](plans-v2.4.0.json) · [Historical v2.3.0 verification](verification.json) · [Historical v2.3.0 plans](plans.json)

## Start, stop, and verify

Run these commands from the biotech-knowledge-services repository root in PowerShell 7 with Docker Desktop running. Start the canonical database and apply the Jensen fixture before running the evidence verification. The API imports the existing build outputs from `apps/graphql-api/dist` and `packages/schema-workspace/dist`; run `pnpm build` on a fresh checkout.

```powershell
.\docs\plans\consumer-longevity-pilot\canonical-jensen\graphql\start.ps1
node apps/graphql-api/local-jensen/verify.mjs
node apps/graphql-api/local-jensen/plans.mjs
```

For a GraphQL POST, retrieve the published operation ID:

```powershell
$operation = Invoke-RestMethod -NoProxy http://127.0.0.1:7494/operation
Invoke-RestMethod -NoProxy -Method Post -Uri http://127.0.0.1:7494/graphql -ContentType application/json -Body (@{id=$operation.operationId} | ConvertTo-Json)
```

Use `start.ps1 -Stop` to reclaim the reader's memory. It verifies the fixture identity, loopback listener, Node process and script before stopping that process. Use `start.ps1 -Restart` after changing the local profile. The Docker database has its own lifecycle. The HTTP routes perform reads only; all canonical ingestion goes through the BKS executor.
