# Source intake: magnitude of research projects (Human Upgrade, 2026-11-23)

This plan sizes the research projects that can be built on one podcast corpus. It covers:

- the corpus itself;
- what accumulation and preparation cost (measured);
- what derivation and adjudication cost (measured on a pilot, then extrapolated);
- the tiers that make a research project robust.

It is a proposal. Nothing here is approved spend.

## Contents

- [Measured](#measured)
- [Cost model](#cost-model)
- [What makes a research project robust](#robust)
- [Recommended tiers](#tiers)
- [Decisions for John](#decisions)

<a id="measured"></a>
## Measured

### Corpus (backfill of 2026-11-23)

Source: `source_intake` on biotech-db after the full backfill. 1,477 site episodes (2011-08 to 2026-11) and 1,403 hours
of audio. The run had 0 failures.

| Era | Episodes | Publisher transcript | No transcript, on YouTube | No transcript, audio only | Nothing | Hours without transcript |
| --- | --- | --- | --- | --- | --- | --- |
| 2011–14 | 183 | 2 | 1 | 169 | 11 | 147 |
| 2015–17 | 268 | 5 | 21 | 233 | 9 | 253 |
| 2018–20 | 335 | 249 | 16 | 69 | 1 | 76 |
| 2021–23 | 366 | 302 | 32 | 32 | 0 | 46 |
| 2024–26 | 325 | 320 | 5 | 0 | 0 | 5 |
| **All** | **1,477** | **878 (59%)** | **75** | **503** | **21** | **527** |

The 878 prepared transcripts:

- hold **9.86 million words** in **31,313 research chunks**;
- are about 9,000–14,000 words per episode;
- come as docx, PDF and HTML, and most carry media timecodes and speaker labels.

The other records:

- **Feed:** joined for every episode that has audio (1,451).
- **YouTube:** matched for 654 episodes (455 by a page embed unique to the episode, 199 by a scored catalog match).
- **Business metadata:** 1,389 sponsor, partner and host-brand rows (extractor v5), with 99 distinct sponsor domains
  in the sponsor lists and 48 episodes whose show notes open with a partner offer.
- **Guests:** 1,097 distinct guest-name candidates; 284 episodes have no guest identified (solo, Q&A, mini-episodes
  and brand episodes).
- **Chapters and links:** 3,525 chapters and 6,010 classified links.
- **Raw captures:** 3,835 content-addressed blobs (994 MB), all mirrored to the bucket.

### Derivation pilot (one structured-output call per episode, effort `high`)

| Episode | Transcript | Model | Input tokens | Output tokens | Segments | Claims | Priority 4–5 | Cost |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1456 JP Sears (2026) | docx | Opus 5.5 | 32,371 | 20,581 | 12 | 31 | 9 | $0.54 |
| 1456 JP Sears (2026) | docx | Sonnet 5.5 | 32,371 | 14,348 | 11 | 36 | 8 | $0.21 |
| 1445 Kiran Krishnan, Calroy partner episode (2026) | docx | Opus 5.5 | 24,487 | 22,171 | 13 | 37 | 13 | $0.54 |
| 671 Naomi Whittel (2020) | PDF | Sonnet 5.5 | 22,399 | 17,421 | 11 | 39 | 8 | $0.22 |
| 1337 Alberto Villoldo (2025) | HTML | Sonnet 5.5 | 24,513 | 18,716 | 14 | 44 | 14 | $0.24 |

At effort `medium`, Opus 5.5 stopped after one segment and no claims ($0.20 wasted). The stage now rejects that
output and defaults to `high`. Both models found the same high-priority claims on 1456, for example:

- the TRAVERSE trial "found TRT decreases cancer, heart disease and all-cause mortality" (TRAVERSE was a
  cardiovascular safety, non-inferiority trial);
- "testosterone dropped 54% in 50 years";
- "one minute of daily pain raises dopamine receptor sensitivity 250%".

On 1445 the six priority-5 claims are all about the episode partner's products (Cartigenix cartilage regeneration,
Vascanox "the only 24-hour nitric oxide product", Arterosil "restores the glycocalyx to age 20"). They are typed
`MANUFACTURER_CLAIM` with the interest flagged ("Guest works with Calroy, which makes Cartigenix and is the episode
partner").

Model spend in this session: $1.94 (six derivations, one of them the discarded medium run).

<a id="cost-model"></a>
## Cost model

| Stage | Unit cost | Full corpus | Notes |
| --- | --- | --- | --- |
| Accumulate (sync) | $0 | about 2 h once, then minutes a week | 2 requests per episode at 750 ms spacing |
| Store | 994 MB for the corpus | about 0.7 MB per new episode | content-addressed; pages dominate; MP3s not archived (50 MB file limit) |
| Prepare publisher transcripts | $0 | about 2 s per episode | docx, PDF and HTML readers |
| Fill missing transcripts | YouTube auto-captions $0; ASR about $0.36 per hour of audio | 527 h: about $0 for the 75 episodes on YouTube; ASR for the other 503 is roughly $150–200 at hosted-Whisper rates (verify current pricing) or free but slow on local hardware | captions only when the episode is matched on YouTube |
| Derive (segments, claims, questions) | Opus 5.5 $0.54, Sonnet 5.5 $0.22; Batch API halves both | 878 transcripts now: Opus about $475 ($237 batched), Sonnet about $193 ($97 batched); about 1.7× that with every episode transcribed | effort `high` |
| Canonicalize claims across episodes | embeddings about $0.00002 per claim, plus an LLM merge pass | about $20–60 | the same claims recur across hundreds of episodes |
| Adjudicate (eve mission, 15 claims) | $3–5 per mission, about $0.25 per claim | depends on tier | primary-source evidence, interest-weighted |

<a id="robust"></a>
## What makes a research project robust

The unit of research should not be an episode, because claims repeat across the corpus: testosterone, mold, nitric
oxide, fasting and sponsors' products come up again and again. A robust research project is one **canonical claim
cluster**. It needs:

1. **Occurrence base.** Every occurrence across episodes, with verbatim quote, media time, speaker and the speaker's
   interest. The count of independent speakers matters more than the count of mentions.
2. **Evidence base.** Primary sources (RCTs, systematic reviews, trial registrations, FDA/EMA records, product labels),
   each labelled with its independence (`INDEPENDENT`, `INTERESTED_PARTY`...) and what population and dose it covers.
3. **A verdict per wording**: what the evidence supports, where the speaker's wording goes beyond it, and what remains
   insufficient.
4. **Interest overlay.** Episode partner, sponsor, host-owned brand and guest-affiliated product, from the source
   intake business metadata and the derivation.
5. **Re-adjudication when evidence moves.** The verdict is an `Assessment` with method version and date, so new trials
   or retractions reopen it.

Priority is high-priority claim × number of independent occurrences × interest present × consequence (a
health decision someone could make).

<a id="tiers"></a>
## Recommended tiers

| Tier | What | Model spend | Result |
| --- | --- | --- | --- |
| T0 (done today) | Accumulate and prepare the full corpus; YouTube matches; business metadata | $0 (the derivation pilot spent $1.94) | 1,477 records, 878 research-ready transcripts, the bucket archive |
| T1 pilot | Derive 30 episodes stratified by era and sponsorship (Sonnet batched, plus Opus on 10 to compare); adjudicate 2 episodes with eve missions | about $15 | measured claims per episode, dedup rate, cost per adjudicated claim, verdict quality |
| T2 corpus derivation | Derive all 878 transcripts through the Batch API; fill transcripts from YouTube captions | about $100–240 | about 32,000 claim candidates, about 9,000 of them priority 4–5 |
| T3 canonicalize | Embed and cluster claims across episodes; rank clusters by priority × independent occurrences × interest × consequence | about $20–60 | the ranked list of research projects |
| T4 adjudicate | eve missions on the top 100 clusters (primary evidence, interest overlay, wording verdicts) | about $300–800 | 100 robust evidence assessments, written back as verdicts and as graph Assessments |
| Steady state | Weekly incremental sync (about 4 episodes), derive, adjudicate new high-priority claims, re-adjudicate when evidence moves | about $5–15 a week | a growing, versioned evidence base |

The pilot numbers (37 claims and 10 high-priority claims per episode, $0.22–0.54 per derivation) come from four
episodes. T1 exists to replace those extrapolations with measured rates before T2 spends real money.

<a id="decisions"></a>
## Decisions for John

1. **Derivation model.** Sonnet 5.5 at effort `high` ($0.22, same top claims on the shared pilot episode) or
   Opus 5.5 at effort `high` ($0.54). Recommendation: Sonnet for the corpus, Opus for sponsored and partner
   episodes, then compare in T1.
2. **Spend ceiling for T1–T4.** T1 fits the usual per-session ceiling; T2–T4 need an explicit budget.
3. **Missing transcripts.** Use captions only (free, covers 75 of 599), or add ASR for the 503 audio-only episodes
   (2011–2020).
4. **Schedule.** `bks-intake run` daily, either as a Windows scheduled task on the laptop or as a scheduled cloud
   job. Fly deploy is on hold, so not there.
5. **Graph projection target.** Write MediaWork/Chunk/Claim through `kg-ops` intents to the disposable biotech-graph
   now, or after the T1 pilot.
