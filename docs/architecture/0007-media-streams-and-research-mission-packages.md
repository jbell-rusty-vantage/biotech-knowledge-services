# ADR 0007 — Media streams and research mission packages

Status: accepted for startup mode · 2026-11-23. Implemented and run against biotech-db (`source_intake` migrations
0004 and 0005). Mission Control does not consume packages yet.

## Contents

- [Question](#question)
- [Decision](#decision)
- [Module boundaries](#boundaries)
- [Consequences](#consequences)
- [Not built](#not-built)

<a id="question"></a>
## Question

Source intake started as one site adapter for one publisher (daveasprey.com). Adding Huberman, Brecka and seven more
publishers raised three questions:

- How is a publisher with a podcast feed and one or more YouTube channels stored without one adapter per site?
- How are the same episode's copies (MP3 in the feed, video on YouTube) joined?
- What durable thing does a person hand to a research agent?

<a id="decision"></a>
## Decision

### 1. Publisher, stream, work, rendition

| Concept | Table | Graph |
| --- | --- | --- |
| Publisher: a person or organization, plus its interest registry | `publisher` | `Person` / `Organization` |
| Stream: one distribution channel (podcast feed, YouTube channel or playlist, publisher site) | `stream` (was `source`) | `Channel` |
| Item: one thing captured from one stream; an unmerged item is a **work** | `asset` (view `work`) | `MediaWork` |
| Rendition: a work's copy on one stream | `rendition` | `RENDITION_OF` |

Every item gets a `self` rendition. Rendition linking matches a publisher's secondary-stream items (YouTube uploads)
to its primary works (podcast episodes). A match re-points the item's rendition to the work and sets
`asset.merged_into`. Matching uses video ids the publisher's own page embeds first, then a scored title, guest,
duration and date match.

The YouTube columns on `asset` are gone. The 662 earlier yt-dlp matches were carried into `rendition` by the
migration, and the YouTube stream sync adopts them.

### 2. Streams are registry data, adapters are generic

Publishers and streams are declared in `registry/publishers/*.json` (`source-intake.publisher.v1`).

**Adapters.**
- `podcast-rss` covers any feed. It archives each item's verbatim XML plus the channel header, not the full feed on
  every run.
- `youtube-channel` covers any channel through the YouTube Data API.
- Site adapters stay only where a publisher's site is the primary listing (`daveasprey-wordpress`).

**Page enrichers.** An enricher (`hubermanlab-webflow`, `performpodcast-astro`) adds what only the publisher's site
has: cited works, chapters, the embedded video id, and public transcripts. Enrichers are pure over stored bytes, so
re-extraction reproduces them.

**Verification.** A stream is registered only with evidence: the publisher's site or official feed links it, or the
owner confirmed it. Look-alike channels exist; for Ben Greenfield, the brief's handle is not the one his site links.

### 3. One record shape

`WorkRecord v1` (`source-intake.work-record.v1`) replaces `EpisodeRecord`. It holds:

- stream-neutral fields;
- `citations`;
- a `transcript` reference with `access` (`public`, `members_only` or `unavailable`) and `textBasis`;
- `extensions` per stream kind.

All 1,477 Human Upgrade records were re-extracted from stored captures, with no page requests. The derivation input
hash is unchanged, so earlier derivations still match.

### 4. Transcript policy is enforced in code

The order is: publisher website, publisher feed (`podcast:transcript`), YouTube captions (free yt-dlp drip, capped
per run), then ASR (budgeted, not built).

**Members-only transcripts are never read.** Huberman Lab's are served in the page HTML behind a client-side Premium
gate, and Attia's sit behind a login. A test asserts that gated text never reaches the record.

**The basis is recorded.** Every prepared transcript records its basis (`PUBLISHER_TRANSCRIPT`, `PUBLISHER_CAPTIONS`
or `AUTO_CAPTIONS`) and the publisher's caveat, for example Perform's speech-recognition notice.

### 5. A browsable tree next to the byte store

The `publish` stage writes `media-streams/<publisher>/<stream>/works/<yyyy>/<date>_<slug>/…` to a private bucket:
work.json, description.md, chapters, transcript source, normalized text and chunks, and derivations.

- The tree is regenerable.
- `published_object` makes it idempotent: a file is written only when its hash changes.
- The content-addressed `source-intake` bucket stays the authority for raw bytes.

### 6. Research mission packages

`research-mission-package.v1` is what a person composes and a coordinator agent receives:

- an objective, questions and success criteria;
- selections (`si:work/…`, `si:claim/…`, `si:segment/…/n`, `si:stream/…`, `si:publisher/…`);
- notes, attachments and constraints.

**Sealing.**
1. Each selection's current record is frozen into `snapshot/`.
2. `sealDigest` is computed as sha256 over the canonical JSON.
3. package.json is written to the private bucket `mission-packages`.
4. The draft row becomes immutable. A database trigger refuses edits, and the event history is append-only.

**Locator.** One string, `bks-pkg://<domain>/<id>`. It resolves through `bks-intake package resolve`, `GET /resolve`
on the intake API, or a short-lived signed URL. Resolution re-checks the digest.

**Hand-off.** `toRunRequest` maps a sealed package to a Mission Control run request: the objective, the criteria, and
the package as the single input by locator.

### 7. One exposure layer

`apps/intake-api` (hono, bearer token, local bind) serves people and agents from the same routes:
- the studio in `platform/mission-control-web` calls it server-side;
- the Mission Control coordinator and MCP tools are meant to call it later.

<a id="boundaries"></a>
## Module boundaries

`@bks/source-intake` has one facade (`openSourceIntake`) with internal modules:
- `adapters/` and `enrich/` (capture and extraction);
- `link/` (renditions);
- `prepare/` and `captions/` (text);
- `derive/` (model calls);
- `publish/` (the browsable tree);
- `query.ts` (read models);
- `mission-package/` (contract and store).

The package module depends only on the facade's read side, through a selection resolver. It can move to its own
package once a second domain composes packages.

<a id="consequences"></a>
## Consequences

**Cost and quota.**
- A new publisher costs a registry file and a source set. A new site costs an enricher.
- YouTube API quota is about 2 units per 50 videos; the first backfill of 9 channels used a few hundred of the 10,000
  daily units.

**Breaking changes, callers updated in the same change:**
- the CLI flag `--source` became `--stream`;
- `resolve-video` was replaced by `link`;
- source sets moved to v2 (publisher plus streams; stages sync, link, captions, prepare, derive, publish);
- research packets moved to v2 (adds renditions).

<a id="not-built"></a>
## Not built

- Mission Control does not accept packages yet.
- The graph promoter ([ADR 0006](0006-source-intake-staging-and-graph-bridge.md#not-built)) is not built.
- Site enrichers for Ben Greenfield and FoundMyFitness are not built.
- Hyman's transcripts are behind an email prompt and await an owner decision.
- ASR is not built.
- No OS scheduler is registered for `set due`.
