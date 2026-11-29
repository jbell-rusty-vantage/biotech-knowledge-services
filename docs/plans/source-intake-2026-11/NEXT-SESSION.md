# Next session: more sources, media streams, and research mission packages

Prepared 2026-11-23 for John. It is the starting point for the session that:

1. widens source intake beyond The Human Upgrade (Huberman, Brecka and other biotech voices);
2. makes storage channel-agnostic ("media streams");
3. starts the pipeline web experience, whose first job is to compose durable **research mission packages** that a
   Mission Control coordinator agent can pick up by locator.

Mission Control is not ready to receive packages yet. This session builds the packaging, the durability and the
locator only.

## Contents

- [Outcome (session of 2026-11-23, night)](#outcome)
- [Before the session (John, 10 minutes)](#before)
- [Where things stand](#state)
- [Goal 1: more sources](#sources)
- [Goal 2: channel-agnostic media streams](#streams)
- [Goal 3: research mission packages](#packages)
- [Goal 4: the pipeline web experience](#web)
- [Session order](#order)
- [File references](#files)
- [Decisions to make at the start](#decisions)

<a id="outcome"></a>
## Outcome (session of 2026-11-23, night)

All four goals are implemented, unit-tested and run against biotech-db. Nothing is committed. The design is
[ADR 0007](../../architecture/0007-media-streams-and-research-mission-packages.md#decision); usage is in the
[module README](../../../packages/source-intake/README.md#interface).

**Start-of-session decisions, taken under startup mode.**
1. Sources: all nine candidates plus Dave Asprey are registered at metadata level (free). The website transcript
   checklist was run for every publisher.
2. Spend: none. The yt-dlp captions drip is built; Apify and ASR are not used.
3. Web home: `/studio` in mission-control-web.
4. Packages: biotech only. The locator carries the domain, so another domain can be added without a format change.
5. The graph promoter stays after the new sources.

**What exists.**

| Goal | Built | Evidence |
| --- | --- | --- |
| 1. More sources | Registry `registry/publishers/*.json`: 10 publishers, 19 streams, each with verification evidence. Adapters `podcast-rss` and `youtube-channel`. Enrichers `hubermanlab-webflow` (cited works, timestamps, YouTube id, members-only gate) and `performpodcast-astro` (public transcript pages, with a sitemap lookup for items without a usable link). Ten v2 source sets. | Backfilled: Huberman 461 episodes (6,998 cited works; 335 transcripts members-only and not read), The Drive 466, Ultimate Human 321, Perform 38 (37 public transcripts prepared). Also FoundMyFitness 116; Hyman was still running. YouTube: Huberman 461, Brecka 344 + 12, Galpin 191, Attia 1,333, FoundMyFitness 140. Zero failed items. |
| 2. Media streams | Migration 0004: publisher, stream (renamed from source), rendition, `published_object`. WorkRecord v1. Rendition linking. The `publish` stage writes bucket `media-streams`. | All 1,477 Human Upgrade records re-extracted from stored captures (0 failed; prepared and derived statuses kept). 662 earlier YouTube matches carried into `rendition`. Links: Huberman 458 of 461 (351 by page-named id), Attia 358 of 466, Brecka 268 of 321, FoundMyFitness 90 of 116, Galpin 37 of 38. Published: Dave Asprey 6,766 files (255 MB), Huberman 1,393, Brecka 1,162, Galpin 645; a rerun writes 0. A forced Perform set run succeeded at $0, with every stage skipping current work. |
| 3. Mission packages | Migration 0005 (immutability trigger, append-only events). Contract `research-mission-package.v1`, bucket `mission-packages`, seal, locator resolution, CLI `package new\|add\|remove\|note\|attach\|edit\|seal\|get\|list\|resolve\|events\|handoff`. | First real package `bks-pkg://biotech/rmp_01M85NW9NAWZE5FV6WT8KECF18`: "Do Calroy's cartilage and nitric-oxide claims hold up?". It holds episode 1445, 4 priority-5 claims, and the Huberman stream filtered on "nitric oxide". Sealed: the digest verifies on resolve, and both the CLI and a direct SQL update are refused. |
| 4. Web experience | `apps/intake-api` (hono, bearer token, 127.0.0.1:3210). `/studio` in mission-control-web: Sources, Works with work detail and claim review, Package composer, Runs. Reusable `LocatorBadge`, `CountPill`, `MediaTime` and `StatusTag` in `packages/react`. | API tests pass. `pnpm check` passes in mission-control-web. The studio smoke-test package was sealed, verified and archived. |

**Found this session.**
- Huberman Lab transcripts are in the page HTML inside a Premium `<supercast-gate>`. They are recorded as
  `members_only` and never read.
- The Perform, Ben Greenfield and FoundMyFitness sites post public transcripts.
- Hyman's transcripts are public HTML behind an email prompt.
- Attia, Sinclair, Bryan Johnson and Brecka post none.
- YouTube returned HTTP 429 for caption downloads from this machine, even with impersonation. The drip stops
  cleanly and retries on the next daily run.
- YouTube's API etag changes with view counts, so change detection now uses a content fingerprint.

**Follow-up the same night (John's decisions).**
- Apify is approved as first choice for YouTube transcripts, with a budget of at most $25. It runs through ledger
  `provider_spend` (migration 0006). The free account caps it at 50 a day and $5 a month, so it runs as a daily drip.
- `@bengreenfieldlife` is registered.
- Ben Greenfield's site transcripts are joined to feed items by slug, else by title and date.
- Windows task "BellLabs Source Intake (daily)" runs `set due` at 05:30 (`scripts/register-source-intake-task.ps1`).
- The next feature is planned in [RESEARCH-DERIVATIVES-PLAN](RESEARCH-DERIVATIVES-PLAN.md#pipeline): healing,
  derivatives, a Luna taxonomy, Jev descriptors, and selections with research notes.

**What remains, in order.**
1. **Owner decisions.**
   - Whether Hyman's email-prompted transcripts count as public.
   - Whether to confirm `@bengreenfieldlife` (his site links `@bengreenfieldofficial`).
   - Whether to register `bks-intake set due` with Windows Task Scheduler or a cloud cron (nothing is scheduled).
   - Whether to use a budgeted fallback (Apify or ASR) for Brecka and Huberman, given that YouTube captions are
     throttled.
2. **Enrichers for public site transcripts:**
   - Ben Greenfield: WordPress REST category 3240, about 1,340 transcripts through 2024-06.
   - FoundMyFitness: the hidden Transcription tab on interview pages.
3. **Finish the YouTube backfills.** The Attia, FoundMyFitness, Boundless Life, Lifespan, Bryan Johnson and Dave
   Asprey streams were still running at the end of the session (about 1 s per item to the remote database). The daily
   set runs complete them. Then run `link` and `publish` for those publishers. The Dave Asprey YouTube sync adopts the 662 carried-over matches.
4. **Mission Control intake of a package.** Map `toRunRequest` onto the Deep Agents run request and resolve the
   locator from the coordinator through `GET /resolve`. An MCP tool over the same intake API comes after.
5. **The graph promoter** ([ADR 0006](../../architecture/0006-source-intake-staging-and-graph-bridge.md#ladder)),
   then batching the remote writes.

<a id="before"></a>
## Before the session (done 2026-11-23)

YouTube access is ready. `BKS_INTAKE_YOUTUBE_API_KEY` (project `just-cosmos-437222-b7`, restricted to the YouTube
Data API v3) is in `.secrets/tools.env` and `biotech/biotech-knowledge-services/.env`, and is registered in
`config/env.registry.yaml`. It was verified with `channels.list`:

| Handle | Channel | Videos | Channel id | Uploads playlist |
| --- | --- | --- | --- | --- |
| `@hubermanlab` | Andrew Huberman | 560 | `UC2D2CMWXMOVWx7giW1n3LIg` | `UU2D2CMWXMOVWx7giW1n3LIg` |
| `@ultimatehumanpodcast` | Ultimate Human Podcast with Gary Brecka | 1,866 (includes Shorts) | `UCLHKyx7IhZ_esCs4TSWAjEg` | `UULHKyx7IhZ_esCs4TSWAjEg` |
| `@garybrecka` | Gary Brecka (personal) | 13 | `UC84TQ_5R1nPrWc9lvWVpz7Q` | `UU84TQ_5R1nPrWc9lvWVpz7Q` |
| `@PeterAttiaMD` | Peter Attia MD | 1,820 | `UC8kGsMa0LygSX9nkBcBH1Sg` | `UU8kGsMa0LygSX9nkBcBH1Sg` |
| `@DaveAspreyBPR` | Dave Asprey | 3,279 (the yt-dlp flat catalog saw 1,330) | `UC1KoulyXR8gBGyxv7r6pWQg` | `UU1KoulyXR8gBGyxv7r6pWQg` |

Searching "The Ultimate Human" also returns four look-alike or clip channels (`@theultimatehumanclips`,
`@ultimatehuman_podcast`, `@theultimatehumanpodcast`, `@ultimatehumanpodcastwithgarybr`). A stream is therefore
added only after publisher verification: the channel is linked from the publisher's site or feed, or confirmed by
John. Shorts are filtered by duration (under 3 minutes) or kept as a separate clip stream.

gcloud: keep the personal account in its own named configuration (`gcloud config configurations create belllabs`,
then `activate belllabs` / `activate default`). The default configuration is the Vantage service account. The old key and token in `aiengineer/internal/secrets/` are not
used.

Housekeeping: a Google OAuth client file sits loose at `biotech/client_secret_<id>.apps.googleusercontent.com.json`
(web client, project `deft-bazaar-460619-e4`). The Biotech root is not a Git repository, so it is not exposed, but it
belongs in `.secrets/`.

<a id="state"></a>
## Where things stand

- **The Human Upgrade:** all 1,477 episodes are in biotech-db `source_intake` with raw bytes in the `source-intake`
  bucket. 878 transcripts are prepared, and 4 episodes are derived as a pilot.
- **Recurring ingestion:** source set `human-upgrade` runs daily through `bks-intake set due`. It is idempotent and
  locked, with paid derivation off.
- **Graph bridge:** documented in [ADR 0006](../../architecture/0006-source-intake-staging-and-graph-bridge.md#ladder).
  `graph_projection` exists, but the promoter is not built.
- **Module guide and sizing:** the [module README](../../../packages/source-intake/README.md#interface) and the
  [magnitude plan](MAGNITUDE.md#measured).

<a id="sources"></a>
## Goal 1: more sources

### Candidate sources (probed 2026-11-23)

| Person | Podcast feed (Apple lookup) | Episodes | Publisher transcripts | YouTube handle (to verify with the key) |
| --- | --- | --- | --- | --- |
| Andrew Huberman | Huberman Lab, `https://feeds.megaphone.fm/hubermanlab` (from 2020-12) | 461 | Episode pages (Webflow) have a Transcript tab marked "under human review"; hidden on the episode checked, so coverage needs a count | `@hubermanlab` |
| Gary Brecka | The Ultimate Human, `https://feeds.megaphone.fm/theultimatehuman` (from 2023-09) | 321 | none found yet (`garybrecka.com/podcast` returns 404) | `@garybrecka` |
| Peter Attia | The Drive, `https://rss.libsyn.com/shows/121729/destinations/713489.xml` | 466 | site is WordPress (`wp-json` present); full show notes, transcripts likely members-only | `@PeterAttiaMD` |
| Rhonda Patrick | FoundMyFitness, libsyn feed | 116 | to check | `@FoundMyFitness` |
| Mark Hyman | The Dr. Hyman Show, `https://feeds.megaphone.fm/thedoctorsfarmacy` | 1,294 | to check | `@markhymanmd` |
| Ben Greenfield | Boundless Life, Omny feed | 1,841 | to check | `@bengreenfieldlife` |
| Andy Galpin | Perform, `https://feeds.megaphone.fm/perform` | 38 | to check | `@DrAndyGalpin` |
| David Sinclair | Lifespan, megaphone feed | 25 | to check | `@davidsinclairpodcast` |
| Bryan Johnson | Bryan Johnson Podcast, `https://feeds.megaphone.fm/bryanjohnsonpodcast` | 20 | to check | `@BryanJohnson` |

<a id="transcript-policy"></a>
### Transcript policy: the publisher's website first (John, 2026-11-23)

YouTube transcripts are either rate-limited (yt-dlp) or paid per video (Apify and similar). Transcripts the publisher
posts on their own website are free, unthrottled, usually human-reviewed, and come with show notes, chapters and
sponsor data. That is how The Human Upgrade worked: daveasprey.com supplied 878 transcripts as docx, PDF and HTML
files. **Every new source starts with website discovery.** Paid or throttled channels are used only for the gaps,
and only with a stated budget.

Neither megaphone feed checked (Huberman, Brecka) carries Podcasting 2.0 `podcast:transcript` tags. The order of
preference is:

1. **Publisher website.** A transcript on the episode page (a tab or section, as on hubermanlab.com) or a linked
   file (`.docx`, `.pdf`, `.html`, `.txt`, as on daveasprey.com). Free and the best quality; captured with the page.
2. **Publisher feed.** `podcast:transcript` in the RSS feed, when present. Free.
3. **YouTube captions, for the gaps only.**
   - The official API's `captions.download` works only for videos you own, so it does not help here.
   - `yt-dlp --write-auto-subs` is free but rate-limited. Use it slowly (one video at a time, with backoff) and as a
     background drip, not a bulk pull.
   - The Apify actor `starvibe/youtube-video-transcript` is already used by AI Engineer
     (`aiengineer/internal/apify-transcript-ingest/ingest.mts`, key `APIFY_API_KEY`). It is paid per video: check its
     current price and get a budget before a bulk run.
4. **ASR on the podcast MP3**, for episodes with neither. Hosted-Whisper rates, or free but slow on local hardware.
   Budgeted.
5. **None.** The episode stays at L1 (metadata only), and the gap is reported in `promotion_status`.

Every transcript records which of these it came from (graph `TextBasis`: PUBLISHER_TRANSCRIPT, PUBLISHER_CAPTIONS,
AUTO_CAPTIONS, ASR), so research weighs a hand-reviewed publisher transcript above auto-captions.

#### Website discovery checklist (run for each new publisher before writing an adapter)

1. **Platform.** Fetch one episode page and identify the site builder: WordPress (`/wp-json/` present, so list
   posts by REST category the way daveasprey.com works), Webflow (`w-tab` markup, as on hubermanlab.com), Squarespace,
   Ghost, or custom. Check `/sitemap.xml` and `robots.txt` for an episode sitemap and crawl rules.
2. **Transcript location.** On 3 episodes from different years, look for:
   - a transcript tab or section in the page HTML, including hidden tabs (`w-condition-invisible` means empty on
     Webflow, so count only filled ones);
   - links whose text or URL contains "transcript", especially files under the site's uploads path;
   - a separate transcript page per episode.
3. **Coverage.** Count how many episodes have a transcript, by year, before building anything. Daveasprey.com went
   from 98% of episodes since 2024 to about 1% before 2015.
4. **Format and quality.** Timecodes (a `[hh:mm:ss]` cue every few seconds is ideal), speaker labels, and publisher
   caveats such as "under human review" (kept as `textReviewNote`).
5. **Access.** Members-only or paywalled transcripts (likely on peterattiamd.com) are recorded as unavailable. Do
   not bypass a login or paywall.
6. **Politeness.** One request at a time per host (750 ms spacing, as today), an identifying User-Agent without
   personal details, and raw bytes kept so extractor changes never need a re-crawl.

Third-party transcript sites (aggregators that repost podcast transcripts) are not a source unless the publisher
endorses them. Their quality and rights are unknown.

#### What is known so far

| Publisher | Website transcripts | Next check |
| --- | --- | --- |
| Dave Asprey (daveasprey.com) | yes: docx, PDF and HTML files, 878 of 1,477 episodes | — (adapter done) |
| Andrew Huberman (hubermanlab.com, Webflow) | a Transcript tab marked "under human review"; empty on the one episode checked | count filled tabs across years |
| Gary Brecka | none found (`garybrecka.com/podcast` returns 404) | find the podcast's own site from the feed's `<link>` and the YouTube channel's links |
| Peter Attia (peterattiamd.com, WordPress) | show notes public; transcripts likely members-only | confirm on 3 episodes; record as unavailable if gated |
| Rhonda Patrick, Mark Hyman, Ben Greenfield, Andy Galpin, David Sinclair, Bryan Johnson | not checked | run the checklist |

### Two generic adapters, then site adapters where they pay off

The adapter contract stays the one in `packages/source-intake/src/adapters/types.ts`.

- **`podcast-rss`** (any feed): items, enclosure audio, duration, show-notes HTML, chapters when the feed has them,
  and `podcast:transcript` when present. It covers every row above on day one, at L1 metadata.
- **`youtube-channel`** (any channel, YouTube Data API v3):
  - `channels.list` (`forHandle`) gets the uploads playlist.
  - `playlistItems.list` pages the uploads.
  - `videos.list` returns duration, description, tags, publish time and caption availability, 50 per call.

  About 1 quota unit per 50 videos, so a 1,000-video channel costs about 40 units of the 10,000 daily default.
  Captions come through the transcript chain above.
- **Site adapters** only where the publisher hosts transcripts or richer notes: `hubermanlab-webflow` (Transcript tab
  plus timestamps), and `peterattia-wordpress` if transcripts are public. `daveasprey-wordpress` is the existing
  example.

Prior art to reuse rather than rewrite: the AI Engineer research-starter skills
(`aiengineer/.cursor/skills/ingest-youtube-research-starters/SKILL.md`) and the Apify ingest above. Their runner
folder `research_starter_pre_research_agent/` is no longer at the path the skill names; only the local copy in
`aiengineer/internal/apify-transcript-ingest/` remains.

<a id="streams"></a>
## Goal 2: channel-agnostic media streams

### Model

- **Publisher:** a person or organization (Andrew Huberman, Gary Brecka). This is also where interest data lives:
  companies founded, sponsors and products.
- **Stream:** one distribution channel of a publisher: a podcast feed, a YouTube channel, a YouTube playlist (a
  series), a blog. Graph equivalent: `Channel` (`channelKind`, `platform`).
- **Work:** one episode or video as a piece of content. Graph equivalent: `MediaWork`.
- **Rendition:** a work's copy on one stream (the MP3 in the feed, the video on YouTube). The graph's `RENDITION_OF`
  is the same idea. The cross-stream join (podcast episode ↔ YouTube video) is today's YouTube matcher, generalized.

### Postgres (migration 0004, `source_intake`)

- `publisher` (id, kind, name, links, affiliations json)
- `stream` (id, publisher_id, kind `podcast_feed | youtube_channel | youtube_playlist | site`, platform ids, feed url,
  adapter, adapter config)
- `asset` gains `publisher_id` and stays the work.
- `rendition` (asset_id, stream_id, platform_id, url, duration_seconds, published_at, match method, confidence)
- `source` becomes a compatibility name for stream. Prefer one decisive rename (`source` → `stream`) and update callers.

### Bucket `media-streams` (new, private): browsable views next to the byte store

The content-addressed bucket `source-intake` (`sha256/<hex>`) stays the immutable authority for raw bytes. A new
bucket holds a readable, regenerable folder tree for people and agents. Every file names the extractor version that
wrote it and points back to its raw blobs by hash.

```text
media-streams/
  <publisher>/                                   andrew-huberman, gary-brecka, dave-asprey
    publisher.json                               who, links, affiliations (interest registry)
    <stream>/                                    huberman-lab-podcast, huberman-lab-youtube
      stream.json                                kind, platform ids, feed url, adapter, cadence
      _index/works.jsonl                         one line per work (list without the database)
      works/<yyyy>/<yyyy-mm-dd>_<work-slug>/
        work.json                                normalized record (WorkRecord v1), renditions, raw blob hashes
        description.md                           show notes as Markdown
        chapters.json
        transcript/source.<docx|pdf|html|vtt|json>   the transcript file as captured (copy of the raw blob)
        transcript/normalized.txt
        transcript/chunks.jsonl                  chunk text, offsets, media times, speaker labels
        derivations/<method>@<model>.json        segments, claims, research questions
```

The writer is a `publish` stage in the source set. It is idempotent: a file is rewritten only when its content hash
changes. `EpisodeRecord` generalizes to `WorkRecord v1` (stream-neutral fields plus a stream-specific `extensions`
object).

<a id="packages"></a>
## Goal 3: research mission packages (the durable hand-off)

A package is what John assembles in the web experience and what a Mission Control coordinator agent later receives:
selected sources and artifacts, notes, uploaded files, the objective and the constraints. It must be **durable**
(immutable once sealed) and **addressable** (one locator string).

### Contract `research-mission-package.v1` (draft)

```json
{
  "schemaVersion": "research-mission-package.v1",
  "packageId": "rmp_01JDXXXXXXXXXXXXXXXXXXXXXX",
  "locator": "bks-pkg://biotech/rmp_01JDXXXXXXXXXXXXXXXXXXXXXX",
  "status": "sealed",
  "domain": "biotech",
  "title": "Do Calroy's cartilage and nitric-oxide claims hold up?",
  "objective": "Adjudicate the partner-product claims in episode 1445 against primary evidence.",
  "questions": ["…"],
  "successCriteria": ["…"],
  "selections": [
    { "kind": "work", "ref": "si:asset/<uuid>", "recordHash": "sha256:…", "note": "partner episode" },
    { "kind": "claim", "ref": "si:claim/<uuid>", "recordHash": "sha256:…" },
    { "kind": "stream", "ref": "si:stream/huberman-lab-podcast", "filter": { "topics": ["nitric oxide"] } }
  ],
  "notes": [{ "id": "n1", "createdAt": "…", "bodyMarkdown": "…" }],
  "attachments": [{ "name": "trial.pdf", "contentType": "application/pdf", "sha256": "…", "bytes": 123456, "storageKey": "mission-packages/rmp_…/attachments/sha256/…" }],
  "constraints": { "budgetUsd": 5, "schemaRelease": "biotech-schema-v2.3.0", "deadline": null },
  "createdBy": "john",
  "createdAt": "…",
  "sealedAt": "…",
  "sealDigest": "sha256:…"
}
```

### Durability and the locator

- **Storage.** Bucket `mission-packages` (private) holds `rmp_<ulid>/package.json`, `attachments/sha256/<hex>`, and a
  `snapshot/` folder with a frozen copy of every selected record at its `recordHash`. The package therefore stays
  readable even when the source records change later.
- **State.** biotech-db holds a `mission_package` table (id, status `draft | sealed | submitted | accepted | archived`,
  seal digest, created by, timestamps) and `mission_package_event` (append-only history).
- **Sealing.** Sealing writes the snapshot, computes `sealDigest` over the canonical package JSON, and makes the
  package immutable. A change after sealing is a new package that references the old one.
- **Resolving the locator.** `bks-pkg://biotech/<id>` resolves three ways:
  - `bks-intake package get <locator>` returns the JSON;
  - `GET /packages/<id>` on the intake API (below);
  - a short-lived signed URL to `package.json`.

  A coordinator agent needs only the locator.
- **Mission Control later.** A package maps onto a Mission Control run request (objective, criteria, inputs by
  locator) and onto an eve mission spec. `missionSeed()` already does that for one episode.

<a id="web"></a>
## Goal 4: the pipeline web experience (beginnings)

### Where it lives

- **UI:** `platform/mission-control-web` (Next.js 16, React 19). It is the agreed product frontend, and reusable parts
  go in its `packages/react`. A route group `/studio` (working name: Intake Studio).
- **Data:** a thin BKS HTTP surface, `apps/intake-api`, over the `@bks/source-intake` library. The web app calls it
  server-side. Later the Mission Control coordinator and an MCP server call the same API, so there is one exposure
  layer for people and agents. Credentials stay server-side, as `mission-control-web/AGENTS.md` requires.

### First screens

1. **Sources:** publishers and streams, last run, next due, readiness counts; run a set now.
2. **Works:** filter by stream, date, guest, topic or readiness; open a work to see description, chapters, transcript
   with concept segments, and claims with review buttons (`review decide`).
3. **Package composer:** a basket of selected works, claims, segments and streams; notes; file upload; objective and
   criteria; **Seal**, which shows the locator with a copy button.

<a id="order"></a>
## Session order

1. (Done) YouTube key verified and registered.
2. Migration 0004: publisher, stream, rendition; rename source → stream.
3. Adapters `podcast-rss` and `youtube-channel`, with tests; source sets `huberman-lab` and `ultimate-human`. Run both
   at L1 metadata (cost $0).
4. Transcripts, website first ([policy](#transcript-policy)): run the discovery checklist for Huberman and Brecka,
   count coverage, and build the site adapter where transcripts exist (`hubermanlab-webflow` first). Only then
   consider a slow yt-dlp drip for the gaps; Apify and ASR only with a budget.
5. Bucket `media-streams` and the `publish` stage.
6. `research-mission-package.v1`: contract, `mission_package` tables, bucket `mission-packages`, seal, locator
   resolution, CLI `package new|add|note|attach|seal|get`.
7. `apps/intake-api`, then `/studio` in mission-control-web: Sources, Works and Package composer, against real data.

<a id="files"></a>
## File references

| What | Where |
| --- | --- |
| Source intake module | `biotech/biotech-knowledge-services/packages/source-intake/` ([README](../../../packages/source-intake/README.md#interface)) |
| Adapter contract | `packages/source-intake/src/adapters/types.ts` |
| Existing site adapter (example) | `packages/source-intake/src/adapters/dave-asprey/` |
| Rendition matcher (generalized from the YouTube matcher, done) | `packages/source-intake/src/link/renditions.ts` |
| Source sets | `packages/source-intake/source-sets/*.json`, `src/source-sets.ts`, `src/set-runner.ts`, `json-schema/source-set.v2.json` (v1 retired) |
| Review gate | `packages/source-intake/src/review.ts` |
| eve mission seed | `packages/source-intake/src/mission.ts`; eve agent `platform/agent-knowledge-services/agents/eve-research/agent/lib/mission-schema.ts` |
| Migrations | `packages/source-intake/sql/migrations/0001–0003` |
| Graph bridge | [ADR 0006](../../architecture/0006-source-intake-staging-and-graph-bridge.md#decision) |
| Sizing | [MAGNITUDE.md](MAGNITUDE.md#tiers) |
| Prior YouTube and Apify work | `aiengineer/.cursor/skills/ingest-youtube-research-starters/SKILL.md`, `aiengineer/internal/apify-transcript-ingest/` |
| YouTube key | `BKS_INTAKE_YOUTUBE_API_KEY` in `.secrets/tools.env` and the BKS `.env`; Apify `APIFY_API_KEY` still only in `aiengineer/internal/secrets/.env` |
| Web app | `platform/mission-control-web/` (read its `AGENTS.md` first) |
| Data planes | `docs/navigation/DATA-PLANES-AND-CREDENTIALS.md` (BellLabs root) |

<a id="decisions"></a>
## Decisions to make at the start

1. **First sources:** Huberman and Brecka only, or all nine rows at metadata level (free) and transcripts for two.
2. **Transcript spend:** yt-dlp only (free), Apify for gaps (paid per video), or ASR for audio-only episodes.
3. **Web home:** `/studio` in mission-control-web (recommended), or a separate app.
4. **Package scope for the first cut:** biotech only, or cross-domain from the start (the locator carries the domain).
5. **Pending from earlier:** derivation model and budget, the daily scheduler, and whether to build the graph promoter
   before or after the new sources.
