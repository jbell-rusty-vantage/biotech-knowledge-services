# ADR 0006 — Source intake staging in biotech-db and the bridge to biotech-graph

Status: proposed · 2026-11-23. The staging side (schema `source_intake`, bucket `source-intake`, source sets, review)
is implemented and running. The promotion writer is not built.

## Contents

- [Question](#question)
- [Decision](#decision)
- [Promotion ladder](#ladder)
- [Mapping](#mapping)
- [Mission Control](#mission-control)
- [Not built](#not-built)

<a id="question"></a>
## Question

The Biotech plane has two stores:

- **biotech-db** (Supabase Postgres `bxnetwiimwhtlrjlbtab`) holds Mission Control for Biotech.
- **biotech-graph** (Aura `8032ec07`) holds Biotech entities and evidence.

Published information (podcast episodes first) has to be accumulated, prepared, reviewed, researched and finally
resolved into graph entities. Which store holds what, how do they stay connected, and who writes each one?

<a id="decision"></a>
## Decision

### 1. Three stores, three roles

| Store | Holds | Writer |
| --- | --- | --- |
| Bucket `source-intake` (biotech-db Storage) | Raw bytes as captured: pages, listing JSON, transcript files, feeds, catalogs. Content-addressed `sha256/<hex>`; never modified | `bks-intake` |
| biotech-db schema `source_intake` | The working state: capture log, extracted records, sponsors and links, prepared transcripts and chunks, model derivations, claim candidates, human review, source sets and their runs, and the bridge table | `bks-intake` |
| biotech-graph | Resolved knowledge: Channel, MediaWork, Person, Organization, Source, SourceSnapshot, Chunk, Claim, Assertion, Assessment, Report | `kg-ops` only (intents through plan/apply, Chunk through a projection Activity) |

Postgres is the place where work accumulates and is revisited; the graph is the place for what has been resolved. The
graph is never written directly from SQL, and nothing on the serving path reads `source_intake`.

### 2. The connection is promotion plus a key table, not a database link

Records move from staging to the graph by **promotion**: the promoter builds a `biotech-knowledge-intent.v2`
from staged rows and submits it through the executor's `knowledge.ingestion_plan` and apply. Admission is recorded in
`knowledge_verification` on biotech-db, so the existing write path, admission and receipts apply unchanged.

Every promoted record gets a row in `source_intake.graph_projection`:

- the local kind and id;
- the graph type and `hu:` uid;
- the schema release;
- whether it came through an intent or a projection;
- the intent id and plan digest;
- the hash of the local record at promotion.

Each side can therefore find the other: graph to staging by uid, staging to graph by local id. When a staged record
changes (a publisher edit, a new extractor), its hash no longer matches. The promoter then submits a new intent, which
creates a new SourceSnapshot with `revisionKind` SILENT_CONTENT_CHANGE or NEW_VERSION, and marks the old row
`superseded`. There is no foreign data wrapper or cross-database link: the planes stay independently deployable.

### 3. Shared identity

- **Snapshot identity.** `SourceSnapshot.contentHash` = the blob's `content_hash` (`contentHashBasis` RAW_BYTES),
  and `storageUri` = `supabase-storage://source-intake/sha256/<hex>`. The graph and the bucket name the same bytes.
- **Source identity.** `Source.canonicalUri` = the episode page URL or the transcript file URL.
  `genre` = PODCAST_TRANSCRIPT_PAGE for transcripts, WEB_PAGE for show notes.
- **Run identity.** Every promotion intent carries `context.run`:
  - the Mission Control run when Mission Control drove it;
  - otherwise the `source_set_run` id, with system `bks-intake`.

  Lineage in the graph is `WAS_GENERATED_BY` that Activity.

### 4. Ownership

`source_intake` is owned by `packages/source-intake` while startup mode lasts (migrations in its `sql/migrations/`).
When `biotech-postgres-db-contract` lands Biotech's own Postgres schema, it installs `source_intake` as a pinned
component, as it does for Mission Control and Knowledge Services.

<a id="ladder"></a>
## Promotion ladder

Each episode climbs one rung at a time, and each rung has a gate. The view `source_intake.promotion_status` shows
every episode's rung and its next step.

| Rung | State | Gate to the next rung | Promoted to the graph at this rung |
| --- | --- | --- | --- |
| L0 captured | raw bytes in the bucket, capture rows | page parsed | — |
| L1 extracted | episode record, people, sponsors, links, chapters | a publisher transcript (or captions/ASR) exists | Channel, MediaWork, Source + SourceSnapshot of the page, Person APPEARS_IN (publisher metadata, automatic) |
| L2 prepared | normalized transcript, chunks with media time | derivation budget | Source + SourceSnapshot of the transcript; Chunk through the projection Activity (with embeddings) |
| L3 derived | concept segments, summary, claim candidates, research questions | **human review** (approve, edit, reject, defer), or a policy that auto-approves low-stakes claims | — |
| L4 reviewed | approved claims queued for research | research mission completes | Claim + CLAIM Assertion `OCCURS_IN` the MediaWork, `ASSERTED_BY` the speaker, SourceLocator (quote + MEDIA_TIMECODE) |
| L5 adjudicated | verdict, sources, rationale per claim | evidence report accepted | Assessment / Report with the verdict, evidence edges with `EvidenceIndependence` from the interest data |

Interest data (episode partner, sponsor, host-owned brand, guest-affiliated product) is promoted as Organization,
Brand and Offer at L1. A `HOLDS_STAKE` edge is promoted only when a source evidences it.

<a id="mapping"></a>
## Mapping

Field names in `source_intake` already follow the graph: see the
[module README](../../packages/source-intake/README.md#graph-mapping). The promoter is that mapping table made
executable.

<a id="mission-control"></a>
## Mission Control

A source set (`source-intake.source-set.v2` since [ADR 0007](0007-media-streams-and-research-mission-packages.md#decision): one publisher and its streams; JSON Schema `packages/source-intake/json-schema/source-set.v2.json`) is a
run configuration. A sealed research mission package is the other hand-off: Mission Control receives its locator. Mission Control runs one with `bks-intake set run <name> --run-context '{"system":"mission-control","runId":"…"}'`,
or with the library call `runSet(name, { trigger: "mission_control", runContext })`. The run context is stored on
`source_set_run`, and promotion intents carry it into the graph.

Runs are idempotent:

- A set runs only when it is due or forced.
- Only one process holds a set at a time (Postgres advisory lock).
- Every stage skips work that is already current.

The same call is therefore safe from a timer, from Mission Control, or from a person. Source intakes are
domain-owned: Biotech's live in Biotech Knowledge Services. The adapter contract can move to the shared Knowledge
Services when a second domain needs it.

<a id="not-built"></a>
## Not built

- The promoter (staged rows to v2 intents, and the Chunk projection Activity).
- Verdict write-back from eve research missions (`claims-adjudication.json` to `claim_candidate.verdict`).
- A Mission Control lane that calls source sets.
- A review interface beyond the CLI (`bks-intake review queue|decide`).
