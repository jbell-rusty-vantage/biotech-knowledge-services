# Environment (database and graph variables)

## Offline checkout

Follow [the Run table](../AGENTS.md#run) without application credentials. Build first. The built [schema CLI](../packages/schema-workspace/src/cli.ts) resolves `--dir` before `BKS_WORKSPACE_DIR` and defaults to the repository workspace. For checkout verification leave both overrides unset.

- `doctor --json` verifies the local pin and release files independently of `BKS_SCHEMA_RELEASE_DIR`. Only `--no-pinned` explicitly omits this check for standalone workspace bundles. An invalid checkout pin fails. A semantic skip means the optional generation is absent. [Semantic configuration](../packages/schema-workspace/src/semantic/env.ts) has its own environment lookup. Leave `BKS_SEMANTIC_ENABLED=false` for offline use.
- `verify` re-renders in memory from the [release loader](../packages/schema-workspace/src/release.ts). A nonempty `BKS_SCHEMA_RELEASE_DIR` explicitly selects a different release directory with no fallback. Both checks accept `--expect-release` (full schema release digest) and `--expect-fingerprint` (workspace fingerprint). A mismatch with either expectation exits 3. Check the selected files and overrides before any regeneration.
- `BKS_INTEGRATION=1` opts into service tests. Keep it disabled in an offline shell. [DB plane checks](../packages/kg-ops/src/db-plane.ts) depend on a configured `BKS_BIOTECH_DB_PROJECT_REF` and exempt loopback. A passing guard cannot identify a registered store or authorize changes.

## Deployment hold

The historic resume sequence below depends on missing legacy MC installer inputs. Reconcile those inputs and obtain owner clearance first.

> **Fly deploy on hold (owner, 2026-11-07).** Do not deploy, redeploy or change Fly secrets until the owner closes the
> upcoming Biotech schema change discussion (what changes and how it will work) and the seed research has been run to
> populate the graph. The 2026-10-12 Fly deployment record (`biotech-schema-v2.0.2`) predates the rename. It lists the
> **old** secret names (`NEO4J_*`, and `BKS_VERIFICATION_*DSN` where set); images built from this repository read only
> the `BKS_BIOTECH_*` names below, so a deploy without the secret changes in
> [Before the next Fly deploy](#before-the-next-fly-deploy) breaks them (the GraphQL API refuses to start; the executor
> serves without a graph and never reports ready).
>
> **Resume, in order:**
>
> 1. Owner closes the schema change discussion; author the release in a new `schema/source/<release>/`, generate,
>    `pnpm schema:pin -- --release schema/source/<release>`, `pnpm workspace:build`, `pnpm workspace:verify`
>    ([AGENTS.md](../AGENTS.md), [schema/source/README.md](../schema/source/README.md)).
> 2. Install that release on the Biotech graph (and the KS/Mission Control components it needs) with
>    `scripts/install-biotech.mjs --remote-reinstall` under the gates in [README](../README.md#root-installer-remote-reinstall-and-wipe).
> 3. Run the seed research and ingest its results through the executor (run path chosen by the owner); confirm the
>    graph's newest `KsReleaseMarker` is the new release.
> 4. Read the live Fly state, names only: `bash scripts/fly.sh status -a <app>` and `bash scripts/fly.sh secrets list -a <app>`
>    for each app below (this repository has no deployment record for `bks-biotech-bff`; confirm whether it exists).
> 5. Stage the new names per app (`bash scripts/fly.sh secrets set -a <app> --stage ...`, values from the sources below,
>    never on a shared command line or in a log).
> 6. Deploy the executor, then the GraphQL API, then the BFF if it is used ([executor](deployment/executor.md),
>    [GraphQL API](deployment/graphql-api.md)); `/readyz` must report the new release before traffic.
> 7. Unset the old names (table below); keep one only while a rollback to an image built before the 2026-11-07 env
>    rename must stay possible.
> 8. Record the deployment (release, image digests, secret names) in the deployment docs.

Names only; no values appear in this repository. The database and graph registry is [`config/env.registry.yaml`](../config/env.registry.yaml)
(one entry per variable, with its readers as `file:line`); the database/graph block at the top of
[`.env.example`](../.env.example) mirrors it. Every Biotech credential uses the `BKS_BIOTECH_DB_*` (Supabase/PostgreSQL)
or `BKS_BIOTECH_GRAPH_*` (Neo4j Aura) prefix. There are no aliases: `NEO4J_URI`, `NEO4J_USERNAME`, `NEO4J_PASSWORD`,
`NEO4J_DATABASE`, `NEO4J_READER_*`, `NEO4J_AURA_*`, `SUPABASE_*`, `BKS_VERIFICATION_DSN` and `BKS_VERIFICATION_READ_DSN`
are not supported replacements for the current service credentials.

## Where values come from

- Local runs: preserve existing local logins. Use `.env.example` as a reference for a new, git-ignored `.env`. The executor and the `bks` CLI load
  the file in the process working directory through `load-env.ts` (`BKS_ENV_FILE` names another file, `BKS_NO_ENV_FILE=1` loads none; only the path is
  printed). Fill values from the BellLabs secret files, adding the `BKS_` prefix to each name:
  - `BellLabs/.secrets/biotech-db.env`: `BIOTECH_DB_<X>` becomes `BKS_BIOTECH_DB_<X>` (project ref, URL, keys, JWKS URL,
    admin DSN).
  - `BellLabs/.secrets/biotech-graph.env`: `BIOTECH_GRAPH_<X>` becomes `BKS_BIOTECH_GRAPH_<X>` (instance id, URI, login,
    reader login).
  - `BKS_BIOTECH_DB_VERIFICATION_DSN` / `_READ_DSN` are not in those files: they are the component logins provisioned
    by the Knowledge Services installer for `knowledge_verification` (outbox worker / reader).
- Deployed apps (Fly.io): secrets are set on each Fly app, never read from a file (`BKS_NO_ENV_FILE=1`); non-secret
  settings (`BKS_BIOTECH_GRAPH_DATABASE`, `BKS_BIOTECH_DB_JWKS_URL`) are in each app's `fly.toml` `[env]`.
- Tests use their own disposable names (`NEO4J_TEST_URI`, `NEO4J_EE_TEST_URI`, `NEO4J_TEST_PASSWORD`, `BENCH_NEO4J_*`,
  and the loopback-only `SV11_PG_ADMIN_DSN`, `INSTALL_WIPE_PG_ADMIN_DSN`, `INSTALL_SEAL_PG_ADMIN_DSN`); they never fall
  back to the Biotech plane names, so a filled `.env` cannot point a destructive test at the real databases.

## Variables

| Name | Secret | Read by | Unset means |
| --- | --- | --- | --- |
| `BKS_BIOTECH_DB_PROJECT_REF` | no | executor startup (`apps/executor/src/index.ts`, `mcp.ts` via `assertBiotechDbPlane`) | no plane check |
| `BKS_BIOTECH_DB_URL` | no | product BFF (issuer fallback `<url>/auth/v1`); `SupabaseStorageObjectStore.fromEnv` (library; no process wires it yet) | BFF needs `BFF_SESSION_ISSUER`; Storage custody unavailable |
| `BKS_BIOTECH_DB_PUBLISHABLE_KEY` | no | nothing (declared) | no effect |
| `BKS_BIOTECH_DB_SECRET_KEY` | yes | `SupabaseStorageObjectStore.fromEnv` (library); `bks-intake` uploads to bucket `source-intake` | Storage custody refuses `BKS_AUTHORITY_UNAVAILABLE` |
| `BKS_BIOTECH_DB_JWKS_URL` | no | product BFF session verification | BFF refuses to start |
| `BKS_BIOTECH_DB_ADMIN_DSN` | yes | installers only by the NAME passed to `scripts/install-biotech.mjs --pg-admin-dsn-env` or `database_url_env`; `bks-intake` (packages/source-intake) by this fixed name | installers refuse `TARGET_DSN_MISSING`; `bks-intake` refuses to start |
| `BKS_BIOTECH_DB_VERIFICATION_DSN` | yes | executor dispatch consumer and official-read fallback; `bks admission consume`; installer presence check | dispatch module not advertised; official reads hold (`authority_unavailable`) |
| `BKS_BIOTECH_DB_VERIFICATION_READ_DSN` | yes | executor official reads (read-intent v3) | falls back to `BKS_BIOTECH_DB_VERIFICATION_DSN` |
| `BKS_INTAKE_BUCKET` / `_DATA_DIR` / `_USER_AGENT` / `_POLITENESS_MS` / `_YTDLP` | no | `bks-intake` (packages/source-intake) | defaults: `source-intake`, `runs/source-intake`, generic client name, 750 ms, `uvx yt-dlp` |
| `BKS_INTAKE_YOUTUBE_API_KEY` | yes | the `youtube-channel` adapter; copy of `.secrets/tools.env` | YouTube streams cannot be listed |
| `BKS_INTAKE_MEDIA_BUCKET` / `BKS_INTAKE_PACKAGE_BUCKET` | no | publish stage / mission packages | defaults `media-streams` / `mission-packages` (private buckets on biotech-db Storage) |
| `BKS_INTAKE_APIFY_API_KEY` / `BKS_INTAKE_APIFY_BUDGET_USD` | yes / no | the captions stage (provider `apify`); copy in `.secrets/tools.env` | paid transcripts unavailable; the ledger caps total spend at 25 USD |
| `BKS_INTAKE_API_TOKEN` | yes | `apps/intake-api` (and the studio in mission-control-web, server-side) | the API refuses to start |
| `BKS_INTAKE_API_PORT` / `BKS_INTAKE_API_HOST` | no | `apps/intake-api` | defaults 3210 / 127.0.0.1 |
| `BKS_INTAKE_ANTHROPIC_API_KEY` | yes | `bks-intake derive` when `ANTHROPIC_API_KEY` is unset | derive cannot call the model |
| `BKS_BIOTECH_GRAPH_INSTANCE_ID` | no | nothing (declared) | no effect |
| `BKS_BIOTECH_GRAPH_URI` | no | `neo4jConfigFromEnv` (executor, MCP, CLI), GraphQL API, installers, `scripts/ops`, `scripts/migration` | executor serves without a graph; GraphQL API refuses to start |
| `BKS_BIOTECH_GRAPH_USERNAME` / `_PASSWORD` | password | same as the URI; GraphQL API only as a warned fallback | executor/CLI cannot connect |
| `BKS_BIOTECH_GRAPH_DATABASE` | no | same as the URI (non-secret, `fly.toml` `[env]`) | `neo4j`; GraphQL API refuses in production |
| `BKS_BIOTECH_GRAPH_READER_USERNAME` / `_PASSWORD` | password | GraphQL API (read-only `bks_reader_public_svc`) | falls back to the primary login with a warning |

The executor's ad hoc read bindings name their own variables through `BKS_READ_BINDINGS` (`uriEnv`, `userEnv`,
`passwordEnv`); the deployed value names `BKS_READER_PUBLIC_*` / `BKS_READER_INTERNAL_*`. Those names live in the secret
value, not in code, and are unchanged; a binding's `uriEnv` may name `BKS_BIOTECH_GRAPH_URI`.

## Startup plane check

With `BKS_BIOTECH_DB_PROJECT_REF` set, the executor (HTTP and MCP) exits 78 before serving unless every set
`BKS_BIOTECH_DB_URL`, `_JWKS_URL`, `_ADMIN_DSN`, `_VERIFICATION_DSN` and `_VERIFICATION_READ_DSN` names that ref in
its host (`<ref>.supabase.co`, `db.<ref>.supabase.co`) or its pooler user (`postgres.<ref>`). Loopback hosts are exempt.
The message names only the variable, the ref and the host. Without the ref the check is skipped.

## Installers and the Mission Control target

`scripts/install-biotech.mjs --remote-reinstall` and `wipe` read the admin DSN from the variable NAMED by the target
file's `database_url_env`. Mission Control's Biotech target (`platform/agentic-mission-control/deployments/biotech/target.toml`,
owned there) currently names `BIOTECH_DB_ADMIN_DSN`; export that name with the admin DSN, or have the target name
`BKS_BIOTECH_DB_ADMIN_DSN`, before a remote run from this repository. The graph flags take
`--neo4j-uri "$BKS_BIOTECH_GRAPH_URI" --neo4j-password-env BKS_BIOTECH_GRAPH_PASSWORD`, and the executor configuration
check expects `BKS_BIOTECH_GRAPH_URI`, `_USERNAME`, `_PASSWORD` and `BKS_BIOTECH_DB_VERIFICATION_DSN` by name.

## Before the next Fly deploy

The running machines keep working: they hold the old secret names and run images that read them. The next deploy of
an image built from this repository reads only the new names, so set them first (`bash scripts/fly.sh secrets set -a <app>
--stage ...`, values from the sources above), deploy, confirm `/readyz`, then unset the old names. Keep an old name
only while a rollback to an image built before this change must stay possible.

| App | Set (new names) | Then unset (old names) |
| --- | --- | --- |
| `bks-biotech-graphql-api` (`apps/graphql-api`) | `BKS_BIOTECH_GRAPH_URI`, `BKS_BIOTECH_GRAPH_READER_USERNAME`, `BKS_BIOTECH_GRAPH_READER_PASSWORD` (`BKS_BIOTECH_GRAPH_DATABASE` comes from `fly.toml`) | `NEO4J_URI`, `NEO4J_READER_USERNAME`, `NEO4J_READER_PASSWORD`, and `NEO4J_READER_URI` if present; `NEO4J_USERNAME`, `NEO4J_PASSWORD`, `OPENAI_API_KEY` (legacy v1-rollback secrets, already unread by v2) |
| `bks-biotech-executor` (`apps/executor`) | `BKS_BIOTECH_GRAPH_URI`, `BKS_BIOTECH_GRAPH_USERNAME`, `BKS_BIOTECH_GRAPH_PASSWORD`; `BKS_BIOTECH_DB_VERIFICATION_DSN` / `BKS_BIOTECH_DB_VERIFICATION_READ_DSN` only if the old verification names are set today; optionally `BKS_BIOTECH_DB_PROJECT_REF` (then the verification DSNs must name it) | `NEO4J_URI`, `NEO4J_USERNAME`, `NEO4J_PASSWORD`; `BKS_VERIFICATION_DSN`, `BKS_VERIFICATION_READ_DSN` if present. `BKS_READ_BINDINGS` and the `BKS_READER_*` names it references stay |
| `bks-biotech-bff` (`apps/product-bff`; no deployment record here, confirm in step 4) | none: `BKS_BIOTECH_DB_JWKS_URL` is in `fly.toml` `[env]` (replace the `<supabase-project-ref>` placeholder); secrets `GRAPHQL_API_KEY`, `BFF_ACTOR_PRIVATE_KEY` are unchanged | `SUPABASE_JWKS_URL`, `SUPABASE_URL` if they were ever set as secrets |
