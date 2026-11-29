# Retrieval and document evidence

<a id="start"></a>

Lexical search remains the schema default. Hybrid search found more target cards on the 16 development questions, but gave the reader more material and retrieved fewer exact IDs. The direct evidence path recovered the expected TruDiagnostic row in a live Eve review. Knowledge Services independently supported the vendor attribution and found insufficient evidence for a clinical benefit. [Schema comparison](schema-result.json) · [Evidence rankings](evidence-result.json) · [KS judgments](ks-source-judgment.json)

## Schema search

<a id="schema"></a>

The existing semantic pointer covers 1,193 documents on v2.0.2. Against the v2.3.0 release, 168 changed, 65 were added and 1,025 had attribute-only differences. The full current export was 1,258 documents across 1,049 cards, 2,451,340 bytes and approximately 611,753 tokens. The live test used a separate 78-card selection from diagnostics, studies, supplements and evidence interpretation. All three search arms used those same cards. Domain selection preceded scoring. The historical full-corpus lexical score and the scoped lexical score have different candidate pools. [Schema experiment](schema.mjs) · [Seed cases](../route-cases.jsonl)

| Search | Macro recall@10, 95% bootstrap interval | At least one target in top 10 | Exact ID hit rate | Median discovery tokens | p50 / p95, ms |
| --- | --- | --- | --- | --- | --- |
| Lexical | 0.4219 [0.3073, 0.5313] | 14/16 | 0.500 | 94.5 | 1 / 15 |
| OpenAI semantic | 0.4844 [0.3177, 0.6562] | 13/16 | 0.375 | 111 | 1,236 / 1,650 |
| Hybrid with warm semantic results | 0.5313 [0.3906, 0.6823] | 15/16 | 0.250 | 142.5 | 1 / 2 |

The adapter called OpenAI Vector Store search on generation `longevity-pilot-fa95c400861a`. Its 145 sections all indexed, with 115 byte-identical files reused and 30 fresh uploads. The 16 scored semantic queries ran live, and all 16 hybrid queries reused the matching cached result. Five self-queries returned the intended section first. Six controls passed across a missing store, unavailable semantic-only search, timeout, wrong release, stale workspace fingerprint and an unrecognized hosted hit. Search rehydrated candidates against local release-bound card digests. The experiment did not promote a production generation. The existing qualification rule declined hybrid because the exact-ID rate fell and reading cost rose. No seed case had a paraphrase category label. [Ranked IDs, per-case failures and release fingerprints](schema-result.json)

## Evidence search

<a id="chunks"></a>

The local index covered 22 chunks from the archived 21-page TruAge sample and nine NIH DSLD ingredient rows from Qualia Senolytic label 320866. KS called direct OpenAI `text-embedding-3-small` with 256 dimensions. The three arms used SQLite FTS5, exact cosine similarity, and reciprocal-rank fusion with a constant of 60. All retrieved the target first for 4/4 labelled questions. Two questions refer to the same HbA1c row. Two request constituents from the same label. This comparison offers no evidence of superior vector retrieval on harder, independent questions. [Inputs, digests, model, latencies, top-five ranks and usage](evidence-result.json)

The first 31-item pass reused the single-item smoke request. Replaying the complete batch reused 31/31 vectors in 3 ms and returned the same output digest. Replaying four query vectors used zero provider tokens. An altered heading generated a new input digest and a fresh embedding. In a separate run, a genuine PyMuPDF re-extraction of the original PDF changed the text hash and moved the quote from [16270, 16331) to [13555, 13616). The advice appears twice in both renditions. The HbA1c row remained on page 16 and ranked first against the fasting-glucose row on page 15 in all three arms. Controls recovered 4/4 targets with lexical fallback during an injected embedding outage. [Re-extraction witnesses](reextraction-result.json) · [Outage replay](evidence-fallback.json)

The Eve reviewer invoked `search_evidence_chunks` once through the local host and identified chunk DXR04-14, its page, header and offsets. It rejected contextual hits from other rows and abstained on clinical efficacy. The worker and host can explicitly select direct OpenAI through the existing KS embedding port. The live test exercised that port through a scoped JSONL bridge and Eve’s search tool. Production queue dispatch and persistent cross-process cache behavior remain unqualified. [Eve contract](../eve/review-contract.json) · [Local embedding and search replay](evidence.py)

## Documents and claim support

<a id="documents"></a>

| Original and evidence class | What the source supports | Exact location in the captured rendition |
| --- | --- | --- |
| TruDiagnostic Advanced TruAge Xtra sample, 21 pages | The vendor includes berberine in its HbA1c recommendations. The example contains no controlled outcome for recipients. | DXR04-14, page 16, row [15968, 16331), short recommendation [16270, 16331). [Vendor PDF](https://cdn.prod.website-files.com/6690e254f4f07d1a469bb330/6ad6525c5a93cd6e9b474de3_Advanced-TruAge-Xtra-Sample.pdf) |
| Fitzgerald et al., 2023, seven-page human case series | In six women who completed eight weeks of lifestyle intervention, the reported mean Horvath DNAmAge decrease was 4.60 years. One participant had an unchanged value. The uncontrolled design and different clock implementations limit transfer to consumer products. | FITZ-2, p1 [3396, 3426); FITZ-9, p3 Table 1 [9061, 9079); FITZ-11, p4 [12164, 12187); FITZ-19, p6 laboratory section [19081, 19139). [Original work](https://doi.org/10.18632/aging.204602) |
| Westerman et al., 2018, ten-page observational report | 1,032 generally healthy platform users supplied longitudinal biomarker data. Adherence was incompletely measured, follow-up intervals varied and baseline selection permits regression to the mean. The cohort supports descriptive associations. | WEST-0, p1 [888, 922); WEST-13, p4 [14693, 14728); WEST-23, p6 [24020, 24054). [Original report](https://doi.org/10.1038/s41598-018-33008-7) |
| TruDiagnostic, *When Standard Labs Miss Disease*, vendor vignette | The vendor attributes a plaque finding to a coronary CT angiogram. An anecdote cannot establish a screening test’s diagnostic accuracy. | TRUCASE-2, “Clinical Action,” CT angiogram item [2570, 2630). Native HTML is pageless. [Vendor case](https://www.trudiagnostic.com/case-studies-sub-page-1) |

Fitzgerald’s results paragraph on page 2 reverses the baseline and endpoint means. Recomputing the six participant rows in Table 1 on page 3 gives 55.83 at baseline and 51.23 at endpoint, consistent with the abstract. The unchanged participant is visible in the original table. The study uses a biomarker endpoint and supplies no controlled clinical outcome. [Source arithmetic and capture manifest](document-inventory.json)

KS captured four normalized texts and resolved nine exact selectors. All nine reviewer-authored summary sentences can be traced to their source passage or table in context. Five passages support an attribution and four qualify an interpretation. The two negative controls returned the expected responses: two matches for repeated advice and zero matches for an invented efficacy claim. Local document search recovered the exact cited chunk first on 3/9 body searches, 6/9 entity searches and 8/9 summary searches. At depth five, recovery was 7/9, 7/9 and 8/9. These are in-sample comparisons using reviewer annotations. Entity and evidence-role labels were assigned during review, so their independent accuracy is unmeasured. Per-question timing includes the local KS locator process startup. Search and mechanical verification had zero API spend. [Full scored traces and timing](document-traces.jsonl) · [Per-document denominators, parser and page coordinates](document-inventory.json)

The four-document capture and summary review ran in the Codex harness. Authenticated native KS evaluation covered two candidate claims against DXR04. Separate direct evaluation calls recorded a judge and an auditor observation. The judge supported the narrow attribution and rejected the clinical inference for insufficient evidence. A third observation and the original report were included in the locally sealed run. The readback verified the Ed25519 signature against the component’s active key and recomputed the native manifest, observations-family artifact and all three observation digests. Additional document appraisals are staged reviewer findings. [Sanitized role results](ks-source-judgment.json) · [Seal readback](seal_readback.py)

## Usage and replay

<a id="replay"></a>

Across the initial fixture, Eve query and second text extraction the provider reported 9,418 embedding tokens. The list-price estimate was $0.00018836. The KS judge and auditor consumed 10,393 direct OpenAI tokens and an estimated $0.028498. Two earlier local admission attempts ended before either evaluator was invoked. The receipt-based estimated model subtotal was $0.02868636. The managed index recorded 26 logical search requests including fallback controls, 30 new uploads (102,280 bytes), five other operations and 690,751 indexed bytes, with a one-day expiry since last activity. The provider did not return a bill per direct store search. At $0.10/GB/day the stored bytes would cost about $0.0000691 for one billable day before the account-wide free allowance. Timeout controls and possible SDK transport retries are included in the logical-call reservation, but do not have separate provider charges in these receipts. Eve’s language-model review is accounted for in the Eve arm. The $4 retrieval budget was a reservation. [Managed retrieval pricing](https://developers.openai.com/api/docs/guides/retrieval) · [OpenAI embedding model](https://developers.openai.com/api/docs/models/text-embedding-3-small) · [OpenAI evaluation model](https://developers.openai.com/api/docs/models/gpt-6.1-sol)

Run from BKS with the pinned workspace and built KS retrieval and verification-executor packages. Source snapshots, keys, provider identifiers, vectors, signed packets and the PostgreSQL component remain in ignored pilot custody under `.scratch/consumer-longevity-pilot`. Execute the read-only checks below first. The schema script without `--live` only sizes the scoped corpus. The document script reads retained files, uses the KS local capture store and rebuilds the scored summaries.

```powershell
node docs/plans/consumer-longevity-pilot/retrieval/schema.mjs
python docs/plans/consumer-longevity-pilot/retrieval/documents.py
python docs/plans/consumer-longevity-pilot/retrieval/evidence.py --test-fallback
python docs/plans/consumer-longevity-pilot/retrieval/seal_readback.py
```

Direct runs require the host’s `OPENAI_API_KEY`. The evidence script builds the local index, and `--serve` opens its authenticated loopback search route for a contracted Eve reviewer. The re-extraction script compares the two native table rows. A fresh invocation of the K01 runner creates a verification database on the dedicated local pgvector component, uses two paid evaluator calls and seals a new run. Managed-store qualification requires the generation custody and request ledger. Its budget guard prevents automatic full qualification replay using this run’s remaining reservation. The old default and the dated scoped generation are independently recorded. [Schema run](schema.mjs) · [Evidence run](evidence.py) · [Alternate extraction](reextract.py) · [KS role runner](verify_row.py)
