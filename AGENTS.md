# Biotech Knowledge Services

## What it is and the plan in force

BKS owns the Biotech graph schema, generated workspace, deterministic graph operations and consumer API. [PIN.json](schema/pinned/PIN.json) and the [workspace manifest](workspace/manifest.json) declare **biotech-schema-v2.4.0**. Match the full `schemaReleaseDigest`. The pin records a dirty authoring directory at 87e2c3c. Commit 9c8e77c published the source, pin and workspace together.

For current work use [private BellLabs Issues](https://github.com/jbell-rusty-vantage/belllabs-design/issues). In BellLabs Design, the December 12 Biotech plan points to **U52** for version reconciliation. Check the live assignment before claiming work. Keep private issue contents out of this public repository.

## Run

From this root use Node 22+ and pnpm 11.15.1 ([package.json](package.json)). Start with a clean environment, integration disabled (`BKS_INTEGRATION=0`), no test URIs, release or workspace overrides, and no credentials.

| Task | Offline command or boundary |
|---|---|
| Up | No services needed. In a fresh clone with a populated pnpm cache, use `pnpm install --offline --ignore-scripts --frozen-lockfile` then `pnpm build`. Stop on missing dependencies. |
| Run | `node packages/schema-workspace/dist/cli.js manifest` shows identities and counts. |
| Status | `node packages/schema-workspace/dist/cli.js doctor --json` checks workspace files and the checkout pin. An unconfigured semantic index may skip. |
| Check | `pnpm build` then `pnpm test` then `pnpm workspace:verify`. The last compares the tracked workspace with a fresh in-memory render. CI also runs `pnpm client:pack-check` in a temporary consumer. |
| Live | Graph ping, disposable stack startup, integration tests, executor and API startup need separate target checks and authority. Keep them out of the offline walk. |

## Database and stack

The owner deleted [`bks-executor`](docs/deployment/executor.md) from Vantage on Vercel (reported 2026-12-16). Do not recreate it or deploy it under Overton’s Vercel account unless requested.

Neo4j uses `BKS_BIOTECH_GRAPH_*`. Biotech Postgres/Supabase uses `BKS_BIOTECH_DB_*`, including separate verification logins. Check [environment and target rules](docs/ENVIRONMENT.md) before use. Preserve both local login files and all registered graphs. **Fly deploy, redeploy and secret changes remain on owner hold** since 2026-11-07.

[Historical observations](README.md#current-pin-and-historical-observations) record Aura 8032ec07 at v2.3.0 on November 23, local v2.3.0 readiness on November 28 and Fly v2.0.2 on October 12. Current deployment is unobserved here. Require fresh target-specific executor description, graph marker and DDL evidence before assuming a match.

## Find

[Features, implementation and tests](features/README.md) · [Service navigation](docs/NAVIGATION.md) · [Generated workspace](workspace/START_HERE.md) · [Skill routing](.agents/skills/skill-routing.json).

## Read

[Schema ownership](schema/source/README.md) · [Deterministic execution](docs/architecture/0003-intent-artifacts-and-deterministic-execution.md) · [Shared boundary](docs/architecture/0005-shared-boundary-and-mission-control-adapter.md) · [Versioned interfaces](docs/plans/schema-v2-service-release/INTERFACES.md). Compare dated documents with current code.

## Neighbours

In the BellLabs workspace, shared Knowledge Services owns verification and the Biotech graph binding. Mission Control owns orchestration and deployment targets. The Biotech Postgres contract is a separate wrapper. The BKS installer's legacy MC 1.9.0 inputs are missing from the current MC checkout. Treat installation as blocked.

## Rules

- Never hand-edit [the pin](schema/pinned/), [generated cards](workspace/) or released inputs. For an approved change use a new source release and its workspace inputs. Incompatible schema changes require a major version.
- Version breaking contracts, JSON Schema exports and Python models together. Keep time injected and planning deterministic. Preserve admission, witness checks, one apply transaction under the intent marker and the separate failed-marker exception. Consumer GraphQL mutations are unsupported.
- Keep secrets, PHI, local runs, scratch and custody evidence out of Git. Preserve pilot fixtures. Commit and push only when requested, to main after checks.

## History

[Schema program](schema/program/), earlier [source releases](schema/source/), [dated release records](docs/plans/schema-v2-service-release/) and [pilot software](docs/plans/consumer-longevity-pilot/) are retained evidence. [Repository history](docs/REPOSITORY-HISTORY.md) explains older unresolved hashes.
