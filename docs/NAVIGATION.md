# Biotech service map

Start with [the working guide](../AGENTS.md) and [features and tests](../features/README.md). Paths in the table start at this repository root.

This is **Biotech Knowledge Services**, the domain graph/schema/ingestion/API service. Shared **Knowledge Services** is `BellLabs/platform/agent-knowledge-services`; general **Mission Control** is `BellLabs/platform/agentic-mission-control`. Folder names do not merge their contracts.

| Responsibility | Actual source / contract | Guide and boundary |
| --- | --- | --- |
| Schema discovery and retrieval | `packages/schema-workspace/src/cli.ts`; `schema/pinned/PIN.json`; `workspace/manifest.json`, `workspace/search/index.jsonl` | [Generated start](../workspace/START_HERE.md); [sidecar authority](../schema/sidecars/README.md). Pinned release v2.4.0: 73 node types, 116 relationship types. Counts describe schema possibilities, not live graph data. |
| Native ingestion and graph reads | `packages/kg-ops/src/write/`, `read/`, `admission/`; `packages/contracts/src/{intent-v2,plan-v2,apply-v2,read-v2,envelope}.ts`; `packages/contracts/json-schema/` | [Accepted boundary ADR 0005](architecture/0005-shared-boundary-and-mission-control-adapter.md); [release interfaces](plans/schema-v2-service-release/INTERFACES.md). Legacy `plan.ts`/`apply.ts` and v1 contracts coexist; select the endpoint's version deliberately. |
| Executor HTTP / MCP | `apps/executor/src/index.ts`, `mcp.ts`, `modules/`; `apps/executor/capabilities/biotech-knowledge.capability.json` | [Executor runbook](deployment/executor.md). Supports a bounded capability catalog; ADR 0005 lists unsupported logical interfaces. No live endpoint was queried by this navigation audit. |
| Consumer GraphQL API | `apps/graphql-api/src/main.ts`, `app.ts`, `projection.ts`, `registry.ts`; `apps/graphql-api/projection/`, `operations/`, `generated/` | [Specification](plans/schema-v2-service-release/SPECIFICATION.md), [GraphQL runbook](deployment/graphql-api.md). Reviewed bounded persisted operations and projection, distinct from native ingestion. |
| Product/user API BFF | `apps/product-bff/src/main.ts`, `app.ts`, `config.ts` | Reference BFF validates user sessions and entitlements, signs actor context, keeps service credentials server-side. Source exists; a frontend application was not found. The dated v2 release record ([RELEASE-MANIFEST](plans/schema-v2-service-release/RELEASE-MANIFEST.md)) reports the BFF undeployed; no fresh deployment check here. |
| GraphQL client | `packages/graphql-client/src/index.ts`, `compatibility.ts`, generated operation types | `packages/graphql-client/codegen.ts` binds reviewed operations to printed schema. Regeneration is a code task, not this navigation repair. |
| Source intake | [Python entry point](../packages/source-intake/sync.py), [store](../packages/source-intake/store.py) and [tests](../packages/source-intake/test_intake.py) | [Module README](../packages/source-intake/README.md#interface). Outside pnpm. Even planning accesses external sources and Postgres. The wider API and graph bridge in the architecture notes are design history. |
| Mission Control integration client | `python/biotech-knowledge-client/` | [Client README](../python/biotech-knowledge-client/README.md); native contracts/envelope retain domain meaning. The former adapter path is absent in the current MC checkout. Check shared KS’s Biotech graph binding separately. |
| Skills | `.agents/skills/skill-routing.json`, `.agents/skills/*/SKILL.md` | First-party `biotech-schema-explore`, `biotech-kg-query`, `biotech-kg-ingest`, `biotech-graphql-maintain`; read version/authority overlays before upstream Neo4j skill use. |

For the Human Upgrade podcast, the [daily source intake command and storage layout](../packages/source-intake/README.md) cover publisher discovery, transcript recovery, and chapter ranges in biotech Supabase.

## Agent access to Neo4j

Use the same versioned schema for all four routes. The agent can start with a feature question and expand from the trial slice to any module in the full workspace. The GraphQL SDL travels with the release. Serving a GraphQL endpoint is optional for agent work.

| Route | How the agent works |
|---|---|
| Schema workspace | With filesystem access, start at [the generated workspace](../workspace/START_HERE.md). Use `search`, `get`, `neighbors`, `path` and `context` to discover the identities, evidence edges and write operations the question needs. Bind the context to the release digest. |
| Custom MCP | Without filesystem access, use `schema_search`, `schema_get`, `schema_neighbors` and `schema_slice`. See [read tools](../apps/executor/src/modules/read.ts) for v2, v3 with official-use checks and governed Cypher. For admitted writes, use `kg_plan`, then `kg_apply` with its witness and effect key. |
| Direct Neo4j | Use the [vendored upstream skills](../.agents/skills/_vendor-neo4j/README.md) and Neo4j Browser or a driver. For the discovery experiment, give the agent only the question, connection and permitted operations. Let it discover labels, properties, relationships and populated paths. Give each write comparison its own disposable copy of the starting graph. |
| Neo4j GraphQL | Use a reviewed persisted operation when the consumer projection covers the question. The [Jensen reader](plans/consumer-longevity-pilot/canonical-jensen/README.md) exposes a small trial-evidence view. Record any field or operation the projection cannot express. |

For a fair comparison, freeze the starting graph, release and evidence packet. Run the same trial question on each route. Score the answer against its source selector, distinguish a treatment comparison from change over time, and record calls, time and context size. For write tasks, also compare the stored evidence path and repeat-write behavior. Keep schema hints out of the blind run. Route a missed distinction back to the [schema review register](plans/consumer-longevity-pilot/canonical-jensen/schema-review/README.md).

## Authority and historical status

This repository authors its schema under owner decision SV-D10. The repository now pins [biotech-schema-v2.4.0](../schema/source/biotech-schema-v2.4.0/README.md), approved 2026-12-02 after the Jensen trial review. Its parent v2.3.0 introduced D14 computational biology. At the last recorded check, production Aura `8032ec07` carried the v2.3.0 `KsReleaseMarker` (graph-only re-stamp from v2.2.0 by `scripts/graph-restamp.mjs` on 2026-11-23, after a backup export); a local executor and GraphQL API built from v2.3.0 returned `/readyz` 200 against it on 2026-11-28 (read-only check). Earlier, the Sprint OC W0 disposable reinstall installed the v2.2.0 graph DDL and `KsReleaseMarker` on Biotech Aura `8032ec07` on 2026-10-28 (historical installer `graph-release` `applied`); not re-verified live since, not qualified, and the Fly services were not redeployed. Change the schema in a new `schema/source/<release>/` and follow [schema/source/README.md](../schema/source/README.md): generate with `node scripts/release/generate.mjs --release schema/source/<release>`, pin with `pnpm schema:pin -- --release schema/source/<release>`, then run `pnpm workspace:build`. Releases v2.0.0 to v2.0.2 were authored in the now-absent `../biotech-meta`; that checkout is history, not an edit destination. Never edit the pinned release or generated workspace as a substitute. The release loader verifies the frozen bytes.

Read [STATUS](plans/schema-v2-service-release/STATUS.md), [VALIDATION](plans/schema-v2-service-release/VALIDATION.md) and [RELEASE-MANIFEST](plans/schema-v2-service-release/RELEASE-MANIFEST.md) together for the dated v2 release record. The older `schema/program/PLAN.md` and kickoff packet remain design/history; they do not override current pinned identities. Historical dirty-state/deployment descriptions are not fresh checks. This service's schema-release handoff is separate from the active platform Mission Control sprint.

Use private BellLabs Issues for active assignments. This service does not own general mission scheduling, AI Engineer schemas or all future Biotech applications.

## Local retrieval and generated outputs

From this repository, with its existing built CLI:

```powershell
node packages/schema-workspace/dist/cli.js search 'ingest product label per serving' --mode lexical --limit 5
node packages/schema-workspace/dist/cli.js get node:LabelVersion --field id
node packages/schema-workspace/dist/cli.js doctor --json
node packages/schema-workspace/dist/cli.js verify
rg -n 'product|ingestion|Mission Control|shared|authority' docs/NAVIGATION.md
```

Schema search indexes graph cards, not the BellLabs service inventory. Use the domain/service guides for service selection and API ownership. `workspace/START_HERE.md` documents `find`, `get`, `neighbors`, `path`, `pattern` and bounded `slice`. Schema discovery can run without database access. Semantic and hybrid search are separate optional provider-backed modes; a lexical pass is not an embedding test.

**Resolved task-card drift (v2.1.0).** Older generated guidance referenced `state.attach`. [ProposalV2](../packages/contracts/src/intent-v2.ts) defines the supported contract. A clean rerender establishes file equality only. Check executable guidance against the matching contract version.

Authored inputs live under [schema source](../schema/source/README.md). The renderer uses the verified release to produce cards and indexes. Check with `pnpm workspace:verify`. Only regenerate as part of an authorized change.
