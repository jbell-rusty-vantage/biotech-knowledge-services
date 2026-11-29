# Plan: research derivatives, taxonomy descriptors and research selections

The [Grok High conductor handoff](GROK-HIGH-CONDUCTOR.md#start) governs the expanded 850-episode run and claim promotion.

Prepared 2026-11-23 for John. The [November 24 implementation](#pilot) records the revised corpus and review flow. The original [corpus inventory](#corpus) is dated November 23. The plan extends the source-intake module
([README](../../../packages/source-intake/README.md#interface),
[ADR 0007](../../architecture/0007-media-streams-and-research-mission-packages.md#decision)).

<a id="pilot"></a>
## November 24 implementation and review

The frozen cohort `podcast-research-2026-11-24` contains 100 Human Upgrade episodes, 10 Boundless Life episodes and 20 Huberman Lab episodes. Membership uses publication time with the work ID as a stable tie breaker. Missing text keeps its episode and rank. The older 900-work proposal below records the original design.

The local Studio's **Episode research** screen opens the frozen corpus. Each completed work includes the original and prepared chunks, a transcript-only summary, questions, entities, claims, reported practices and bibliographic leads. Selecting a work or descriptor window adds it to a draft research package. Edit the selection's notes and directives in Packages. Sealing freezes the selected evidence, its notes and the package digest for later handoff.

The standalone worker uses the installed Cursor CLI in ask mode with `grok-4.7-low`. The project MCP exposes up to two Crossref metadata searches per call. Each successful analysis retains the tool receipts. A DOI match identifies a bibliographic lead. The Studio shows John's transcript review and taxonomy acceptance separately. The seven-facet Luna draft can be edited in **Taxonomy**. Once accepted, Jev can classify a calibration set or the prepared corpus there with an explicit stage budget. The window maximum serves retrieval. Calibration reports human agreement and false accepts by facet.

Use the **Pilot** episode group to review the newest ten from each show. Search matches titles, transcript passages and the generated research. Grok produces one versioned packet per transcript to share the cost of reading it across derivative kinds. Transcript preparation applies sparse aligned edits and retains the raw chunk when an edit fails validation. The pilot provides bibliographic leads. Speaker-confidence annotation, sponsor-span tagging and independent verification of guest or product identities remain outside this first pass.

Run these from the Biotech Knowledge Services root after `pnpm build`. The caption and audio gaps use the publisher-first policy. Current Greenfield pages expose the transcript in their Fusebox panel, including episodes beyond the older WordPress transcript archive.

```powershell
node packages/source-intake/dist/cli.js research probe
node packages/source-intake/dist/cli.js research freeze
node packages/source-intake/dist/cli.js research status
node packages/source-intake/dist/cli.js research analyze pilot
node packages/source-intake/dist/cli.js research induce 1
# After transcript and summary review
node packages/source-intake/dist/cli.js research analyze full
# After accepting the desired taxonomy version in the Studio
node packages/source-intake/dist/cli.js research describe 1 calibration
node packages/source-intake/dist/cli.js research describe 1 all
```

Luna and Jev take a cumulative dollar ceiling for each stage. Grok records standard-rate equivalents from successful CLI usage counters. `BKS_CURSOR_STANDARD_USD_LIMIT` stops admission of new work after that recorded total reaches the selected value (default 40). In-flight calls can finish above it. The CLI does not return an invoice or the remaining included usage. The first 10 works per show are the transcript and summary review pilot. The owner chooses whether to expand after review. The database holds versioned analysis and descriptors. Local stage commands resume from completed inputs, and the derived transcript is always linked to its immutable parent.

The November 24 pilot reached all 130 raw transcripts and the newest 10 prepared episodes per show. The 30 current Grok packets contain 197 research questions and 58 bibliographic leads. Each initial summary is 95–125 words. Seven longer structured summaries exceed the 400-word target. The three-show Luna draft is `def62cd4-103d-4600-8eb7-0ff0280732ae`, with 27 labels across seven facets. John’s next checkpoint is transcript and summary review before the remaining 90 Asprey and 10 Huberman episodes. Jev passed a live connectivity and response-shape probe. Episode classification and human calibration await taxonomy acceptance.

## Contents

- [What John asked for](#ask)
- [The corpus](#corpus)
- [The pipeline](#pipeline)
- [Stage designs](#stages)
- [Data model](#data)
- [The web feature](#web)
- [Interfaces](#interfaces)
- [Cost](#cost)
- [Order of work](#order)
- [Decisions for John](#decisions)
- [Prior art reused](#prior-art)

<a id="ask"></a>
## What John asked for

> research derivatives (like pre research and expansion), transcript healing and enhancement and initial summary (as
> part of the research derivatives), an initial taxonomy produced with openai gpt-6-luna model, then that taxonomy
> offered to the system one model jev with transcripts (we'll start with the most recent 300 human upgrade podcast,
> huberman podcast and ben greenfield) that outputs taxonomy descriptors for each transcript -> I will then be able
> to select and provide research notes on my selections ; this saves it -> I can then use these in mission control
> when it is ready.

<a id="corpus"></a>
## The corpus

The corpus is the 300 most recent episodes of each of three shows: 900 works. Each needs a prepared transcript
first. Transcripts follow the policy order: publisher website, then publisher feed, then paid YouTube transcripts
(Apify, approved 2026-11-23, at most $25), then free captions.

| Show | Stream | Text source for the 300 most recent | State on 2026-11-23 |
| --- | --- | --- | --- |
| The Human Upgrade | `dave-asprey-human-upgrade` | publisher transcript files (docx, PDF, HTML) | 295 prepared with publisher transcripts. 5 gaps: 4 have no file, 3 files are broken or empty; they go to the Apify drip. |
| Huberman Lab | `huberman-lab-podcast` | site transcripts are Premium-only (not read), so Apify YouTube transcripts (`AUTO_CAPTIONS`) | 50 prepared from Apify; about 249 on the daily drip (25 a day) |
| Boundless Life (Ben Greenfield) | `boundless-life-podcast` | bengreenfieldlife.com transcripts up to 2024-06 (`PUBLISHER_TRANSCRIPT`), Apify for later episodes | Synced: 1,841 feed items and 1,228 `@bengreenfieldlife` videos. Of the 300 most recent, 7 are prepared from the feed's own transcripts (Omny SRT), 281 are linked to a YouTube video for the Apify drip (20 a day), and 12 have neither. The site-transcript re-sync covers the window's early-2024 episodes. Linking uses same-day-plus-same-length and shared show-notes URLs; it is about 95% accurate where the show-notes URL can check it, and contradicted matches are undone. |

**The Apify constraint.** The Apify account is on the free plan:
- $5 a month in total ($2.72 left until 2026-12-22);
- the transcript actor's free tier allows 50 transcripts a day;
- a run past that cap is still billed, so the stage now stops at the first cap message.

The corpus still needs about 494 transcripts, about $2.47. That fits this month as a roughly 10-day drip through the
daily scheduled run (Huberman 25, Ben 20, Human Upgrade 5 a day). Upgrading the Apify plan, decision D0, would
finish it in one run.

The text basis decides how much healing a transcript needs. Auto-captions have no punctuation, no speakers and
misheard terms. Publisher files are mostly clean but use generic speaker labels.

<a id="pipeline"></a>
## The pipeline

Each stage is a source-intake stage like `prepare` and `derive`:
- idempotent, keyed by method version, model and input hash;
- capped by a budget, and recorded in `provider_spend`;
- run from a source set, the CLI, or (later) a Mission Control step.

```text
transcript (raw, immutable)
  └─ S1 heal ─────────────► transcript_version (healed, aligned chunk for chunk)
       └─ S2 derive ───────► derivatives: initial_summary, structured, segments, entities, protocols, claims
            ├─ S3 expand ──► expansion: cited works resolved, guests, products/organizations (bounded web)
            └─ S4 taxonomy (gpt-6-luna, corpus-wide) ─► taxonomy vN (draft) ─► John reviews ─► accepted
                 └─ S5 describe (Jev, per transcript window) ─► descriptors per window and per work
                      └─ S6 select + research notes (studio) ─► saved collection = draft research mission package
                           └─ seal ─► bks-pkg://biotech/rmp_… ─► Mission Control (when ready)
```

<a id="stages"></a>
## Stage designs

### S1 Transcript healing and enhancement

- **Input:** prepared chunks (about 350 tokens each, with media times) and the work record (title, guests, sponsors,
  chapters, cited works). The record supplies the vocabulary for names and compounds.
- **Output:** a new `transcript_version` with `parent` set to the raw transcript. The raw text is never overwritten.
  Each healed chunk corresponds to exactly one source chunk, so media times and chunk references stay valid.
- **Edits allowed:**
  - punctuation and casing;
  - paragraph breaks;
  - misheard terms corrected from the record's vocabulary;
  - speaker turns (`HOST` or `GUEST: <name>`, with a confidence score);
  - ad-read spans marked (`sponsor_read`);
  - filler removed.
- **Edits refused:**
  - adding content;
  - paraphrasing;
  - dropping sentences.
  Enforced by an edit-ratio bound (healed tokens / source tokens within 0.8–1.15) and a word-level alignment check.
  A chunk that fails keeps its source text and is flagged.
- **Model:** decision D1. GPT-6 Luna and Claude Haiku 5.5 have the same list price ($0.10 / $0.50 per M tokens).
  Luna has Batch at half price.
- **Healing depth by basis:** full healing for `AUTO_CAPTIONS`, speaker naming and term check only for
  `PUBLISHER_TRANSCRIPT`.

### S2 Research derivatives: the initial summary and the pre-research set

The derivatives follow the AI Engineer pre-research analysis (`research_video_analysis`), adapted to biotech. The
current `episode-derive-v1` (summary, segments, claims, research questions) is split into separately versioned kinds,
so a derivative can be rerun without paying for all of them:

| Kind | Content | Grounding |
| --- | --- | --- |
| `initial_summary` | 75–125 words, neutral, transcript-only | transcript |
| `structured` | 200–400-word structured summary; why it matters; key takeaways; content form; evidence level | transcript |
| `segments` | concept segments: chunk ranges, title, summary, topics | transcript |
| `entities` | compounds, conditions, interventions, biomarkers, pathways, organisms, products, people, organizations, each with chunk references | transcript + record |
| `protocols` | actionable practices with dose, timing, duration and population as stated | transcript |
| `claims` | the existing claim candidates (types, interest, checkability, priority, evidence needs) | transcript + record |

These derivatives are also what S4 and S5 read, which keeps their token counts small.

### S3 Expansion (pre-research expansion)

A bounded per-work lookup (at most N calls, decision D5):
- resolve cited works: Huberman's show notes carry 6,998 links to papers and books, resolved to DOI or PubMed
  through the Firecrawl research index;
- resolve guest identity and affiliation;
- resolve products and organizations mentioned or sponsoring.

Each result records its source and a verification grade (first-party, independent, unverified), as in the AI
Engineer `source_verification` stage. The expansion feeds the studio and packages; it never edits transcript-derived
fields.

### S4 Taxonomy induction (gpt-6-luna)

1. **Map, per work.** Luna reads the S2 derivatives (not the full transcript) and proposes terms for each facet, with
   chunk references.
2. **Reduce, corpus-wide.** One Luna call over all 900 term lists (well under its 272K-token price threshold)
   produces:
   - a faceted taxonomy;
   - for each label: a code, a definition, an include rule, an exclude rule, and its parent;
   - counts from the map step.
3. **John reviews in the studio.** He can rename, merge, split, delete and redefine labels. Only an accepted
   version (`taxonomy.status = accepted`) is offered to Jev.

Proposed facets (decision D3):

| Facet | Jev question type | Example labels |
| --- | --- | --- |
| Health domain / body system | Choice (primary) + Noul per label | metabolic, cardiovascular, brain and cognition, sleep, hormones, gut, musculoskeletal, longevity |
| Intervention type | Noul per label | supplement, drug or peptide, diet, exercise, light/cold/heat, device, behavioral protocol, diagnostic test |
| Mechanism | Noul per label | mitochondria, inflammation, nitric oxide, circadian, methylation, microbiome |
| Outcome sought | Noul per label | fat loss, cognition, sleep quality, lifespan, performance, pain |
| Evidence basis in the episode | Score (anecdote … RCT-cited) | personal experience, mechanism reasoning, cited trial |
| Content form | Choice | interview, solo, Q&A, roundtable, ad-heavy |
| Commercial interest | Noul | host-owned brand discussed, guest sells the subject, sponsor topic overlap |

Each Choice must fit Jev's 255-option limit. Each label's definition is written as Jev criteria (`choice`,
`alsoTrue` / `alsoFalse`), the same way the AI Engineer course-track classifier does it.

### S5 Taxonomy descriptors (Jev, "System One")

- **Endpoint:** TypeSafe direct, `POST https://api.typesafe.ai/v1/systemone`, model pinned to `jev-1.13.0` (key
  `JEV_API_KEY`, now in the Knowledge Services `.env`; copied to BKS when built). The Vercel AI Gateway route also
  works, but the Vantage Gateway has no credits.
- **Windows.** Jev allows 64k tokens of state plus all questions, and 32k of state plus the longest single question.
  A 1–2 hour transcript is 20k–47k tokens. Each transcript is therefore sent as windows aligned to the S2 concept
  segments, each at most about 8k tokens, with healed text and the work's title and guests. No silent truncation.
- **Questions per window:** one Choice per single-valued facet; one Noul per multi-label term; one Score for
  salience. One request carries all the questions.
- **Aggregation.** A work-level descriptor is the maximum probability over its windows, plus which windows carried
  it. This follows the Jev research note: the maximum is a retrieval heuristic, not a calibrated probability, and the
  studio shows it that way.
- **Calibration.** Before thresholds are trusted, John labels a check set of 40 works in the studio. The report gives
  agreement, coverage and false accepts per facet.
- **Record.** Each descriptor run records the model version Jev returns, the taxonomy version, and input and output
  hashes.

### S6 Selection and research notes

See [the web feature](#web). A saved selection is a research mission package in `draft`; sealing it is the hand-off
already built.

<a id="data"></a>
## Data model (migration 0007, `source_intake`)

```sql
create table transcript_version (                 -- S1
  id uuid primary key, transcript_id uuid not null references transcript(id), kind text check (kind in ('healed')),
  method_version text, model text, input_hash text, text text, text_hash text,
  chunk_map jsonb,          -- [{chunkIndex, startOffset, endOffset, speaker, speakerConfidence, flags[]}]
  stats jsonb,              -- edit ratio, chunks kept as source, speakers found
  cost_usd numeric, created_at timestamptz, unique (transcript_id, method_version, model, input_hash));

-- S2 and S3 reuse derivation (kind in initial_summary|structured|segments|entities|protocols|claims|expansion),
-- with transcript_version_id added; claim_candidate is unchanged.

create table taxonomy (id text primary key, version int, status text check (status in ('draft','accepted','retired')),
  induced_by jsonb, accepted_by text, accepted_at timestamptz, notes text);           -- S4
create table taxonomy_label (taxonomy_id text references taxonomy(id), code text, facet text, parent_code text,
  label text, definition text, include_rule text, exclude_rule text, map_count int,
  primary key (taxonomy_id, code));

create table descriptor_run (id uuid primary key, taxonomy_id text, model_requested text, model_returned text,
  asset_id uuid, transcript_version_id uuid, windows int, input_tokens int, cost_usd numeric,
  input_hash text, created_at timestamptz, unique (asset_id, taxonomy_id, model_requested, input_hash));  -- S5
create table descriptor (run_id uuid references descriptor_run(id), asset_id uuid, taxonomy_id text, code text,
  window_index int,         -- null = work-level aggregate
  chunk_start int, chunk_end int, question_type text, probability real, choice_confidence real, score real,
  primary key (run_id, code, window_index));

create table label_check (taxonomy_id text, asset_id uuid, code text, value boolean, by text, at timestamptz,
  primary key (taxonomy_id, asset_id, code));                                          -- calibration set
```

Packages gain:
- one selection kind, `si:window/<descriptorRun>/<n>`: a transcript window with its descriptors;
- editable per-selection notes, filling the API gap the studio build found.

<a id="web"></a>
## The web feature (`/studio`, mission-control-web)

| Screen | What John does | Reads |
| --- | --- | --- |
| `/studio/corpus` | Sees the 900 works by show and the stage each has reached: transcript basis, healed, derivatives, descriptors. Runs a stage for a show within a budget. | `/corpus`, `/runs`, `/spend` |
| `/studio/works/[id]` (extended) | Reads raw and healed transcript side by side by chunk, with speaker turns; the initial summary and derivatives; expansion results with verification grades; descriptors per window as a timeline. | `/works/:id` + `/works/:id/derivatives` + `/works/:id/descriptors` |
| `/studio/taxonomy` | Reviews the Luna draft: facets, labels, definitions, counts, example works. Renames, merges, splits and redefines labels. Accepts a version. Labels the calibration set. | `/taxonomies`, `/taxonomies/:id` |
| `/studio/explore` | Filters by facet labels (and/or), probability threshold, show and date. Results are works and the windows that carried each label, with the chunk text and a media-time link. | `/descriptors/search` |
| Basket and notes | Adds works, windows, claims and segments to the open collection; writes a note on each selection and on the collection. **Save** keeps the draft; **Seal** produces the locator. | `/packages/*` (exists) + `PATCH /packages/:id/selections/:sel` |

Mission Control later receives the sealed locator (`toRunRequest`, already built). The collection is the unit John
reopens, supersedes or hands off.

<a id="interfaces"></a>
## Interfaces

**CLI verbs** (`bks-intake`):
- `heal --stream <id> [--recent 300] [--model gpt-6-luna] [--budget USD]`
- `derive --kinds initial_summary,structured,segments,entities,protocols,claims --recent 300 --budget USD`
- `expand --stream <id> --max-lookups N --budget USD`
- `taxonomy induce --corpus <name> --model gpt-6-luna --budget USD` and `taxonomy accept <id>`
- `describe --taxonomy <id> --stream <id> --recent 300 --budget USD`
- `corpus define <name> --stream <id>:300 …`. A named corpus makes "the 300 most recent" a frozen list, not a moving
  window.

**Intake API routes:**
- `/corpus/:name`, `/spend`;
- `/works/:id/derivatives`, `/works/:id/descriptors`;
- `/taxonomies`, `/taxonomies/:id` (GET and PATCH while draft, POST accept), `/taxonomies/:id/labels/:code`;
- `/descriptors/search?taxonomy&labels&min&show&from&to`;
- `PATCH /packages/:id/selections/:sel`.

**Provider adapters** behind one interface: `openai` (Luna, Responses API, Batch), `anthropic` (existing derive) and
`typesafe` (Jev). Each one returns usage and cost into `provider_spend`.

<a id="cost"></a>
## Cost (estimates for the 900-work corpus; prices to recheck at start)

| Stage | Tokens (estimate) | Price | Estimate |
| --- | --- | --- | --- |
| Apify transcripts (Huberman and Ben gaps) | — | $0.005 per video | about $3 (ledger-capped; the Apify account is capped at $5 a month) |
| S1 heal (about 550 auto-caption works fully, 350 lightly) | about 20M in / 15M out | Luna $0.10 / $0.50 (Batch half) | about $10 ($5 Batch) |
| S2 derivatives (six kinds) | about 30M in / 4M out | Luna; Sonnet 5.5 for `claims` ($2 / $10) | Luna about $5; with Sonnet claims about $70 |
| S3 expansion | bounded calls | Firecrawl research + Luna | set by D5, for example $10 |
| S4 taxonomy | map about 5M in; reduce about 0.3M | Luna | under $2 |
| S5 Jev descriptors (about 6 windows per work, all questions) | about 60M in | Jev $0.042 / M (output free) | about $3 |

Without Sonnet claims the corpus costs about $30. Claims on Sonnet add about $65. Each stage carries its own budget
in the CLI and source set, like `derive` and `captions` today.

GPT-6 Luna's $0.10 / $0.50 per million tokens comes from OpenAI's 2026-09-22 changelog as quoted by secondary pages;
recheck on the OpenAI pricing page. Jev's $0.042 per million comes from the KS Jev research note
(`platform/agent-knowledge-services/docs/jev/RESEARCH.md`).

<a id="order"></a>
## Order of work

1. **Corpus ready.** Finish the transcripts (running now). Define corpus `recent-300-v1` as a frozen list.
2. **Provider adapters and the spend ledger** for OpenAI and TypeSafe. Copy the keys into BKS by name only.
3. **S1 heal and S2 derivatives** on 10 works per show: John reviews raw against healed text, and the summaries.
   Then the full corpus within the budget.
4. **S4 taxonomy draft**, then the studio taxonomy review screen; John accepts v1.
5. **S5 descriptors** on the calibration set first (the 40 works John labels), then the full corpus.
6. **Studio explore, basket and notes**, plus the selection-note edit and window selections.
7. **S3 expansion** for the works John selects first (cheapest), then corpus-wide if it pays off.
8. **Mission Control** intake of sealed packages (MC side).

<a id="decisions"></a>
## Decisions for John

0. **D0 Apify plan:** keep the free plan and the 10-day drip (no cost beyond usage, about $2.50), or upgrade the
   account so the corpus fills in one run. The usage would still be about $2.50; the plan fee is extra and outside the
   $25 transcript budget.
1. **D1 Healing model:** GPT-6 Luna (recommended: Batch halves the cost, and it is one vendor with S4) or Claude
   Haiku 5.5 (same list price, no OpenAI key path to set up).
2. **D2 Claims model:** keep Sonnet 5.5 for `claims` (best quality, about $65 for the corpus) or Luna (about $3) with
   Sonnet only for the works you select.
3. **D3 Facets:** accept the seven proposed facets as the induction frame, or let Luna propose facets too.
4. **D4 Healing depth for publisher transcripts:** speaker naming and term check only (recommended), or full
   healing.
5. **D5 Expansion bound:** lookups per work and budget (proposal: 5 lookups, $10 for the corpus, selected works first).
6. **D6 Corpus freeze:** the 300 most recent per show as of the run date (recommended, reproducible) or a rolling
   window.
7. **D7 Calibration set:** 40 works you label before Jev thresholds are used in explore, or use raw probabilities
   with a warning.
8. **D8 Total budget** for the first full corpus run (proposal: $40 without Sonnet claims).

<a id="prior-art"></a>
## Prior art reused

- **AI Engineer pre-research:** the nine-stage packet and `research_video_analysis` fields (initial summary 75–125
  words, structured summary, why it matters, takeaways, concepts, source verification).
  `aiengineer/.cursor/skills/starter-research-local/SKILL.md`.
- **Jev course-track classifier:** Choice plus Noul criteria and the request shape.
  `platform/agent-knowledge-services/scripts/experiments/jev/local/classify-video-tracks.mjs`. Limits and caveats:
  `platform/agent-knowledge-services/docs/jev/RESEARCH.md`.
- **Source intake:**
  - the derive stage and its cost guard;
  - the claim review gate;
  - packages, locators and hand-off (`toRunRequest`);
  - the studio screens and the intake API.
