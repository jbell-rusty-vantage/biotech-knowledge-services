<a id="start"></a>
# Finding schema cards and reading source evidence

The feature-guided router provides a local first pass for questions about formulation materials, applicability, diagnostic output and document rows. On 16 development questions its mean recall at ten was 0.729, compared with 0.427 for lexical search and 0.359 for structured search. It recovered 40 of 54 requested cards and at least one for every question. The paired 95% bootstrap interval for the improvement over lexical search was 0.135 to 0.484. Development cases informed the route design. Independent evaluation is needed to judge how well it handles new language. [Original baseline replay](baseline-freeze.json) · [Per-question rankings and costs](development.json)

The CLI accepts a question and a stage. The supplement and diagnostic examples show which cards, joins, evidence requirements and unresolved details the agent saw before retrieval and intent construction. The median warm development route took 2.6 ms and emitted 5,326 bytes of structured context. The discovery field alone was an estimated 112.5 tokens. Separate process-start measurements are included in the traces. [Stage inputs and outputs](stage-traces.json)

```powershell
node packages/schema-workspace/dist/cli.js consumer-route "Which patent example establishes the material in this softgel formulation?" --stage preflight --json
node docs/plans/consumer-longevity-pilot/navigation/score-routes.mjs docs/plans/consumer-longevity-pilot/route-cases.jsonl .scratch/consumer-longevity-pilot/development-replay.json
```

The diagnostic inventory records each profile's register text and the signals used to suggest facets. Eighty of 161 profiles contained at least one recognized signal. All nine categories had a candidate. A candidate identifies material for inspection. The specific assay version and validation population still need edition-level source evidence. [Profile-level inventory](diagnostic-facets.json)

## Paid bounded decisions

Jev, OpenAI Decisions and Sol each evaluated the same 19 payloads through a shared KS decision contract. Sixteen asked each arm to select among a fixed union of schema cards. Three tested eight downstream predicates for row selection, attribution and applicability. All three arms returned the expected eight downstream decisions. Predicate accuracy depends on agreement with the finite gold card list. [Frozen inputs](decision-cases.json) · [Matched-input scores, errors and latency](decision-summary.json)

| Decision arm | Mean route recall at ten | Correct predicates | Estimated USD across 19 requests |
| --- | ---: | ---: | ---: |
| Jev | 0.693 | 138 / 230 | 0.000945 |
| OpenAI Decisions | 0.578 | 138 / 230 | 0.004800 |
| Sol via OpenAI Responses | 0.714 | 139 / 230 | 0.057598 |

The estimates use recorded token usage and the study's rate table. The deterministic route had the highest development recall. A paid rerank therefore added expense without increasing average recall on these questions.

## TruAge page 16

The disposable graph writer projected 22 immutable text chunks from the captured PDF. The witness chunk mentions berberine and covers the HbA1c locator. A native, signed KS report supported the narrow vendor attribution and found insufficient evidence for the separate clinical claim. The local bridge validated the native signature and observation digests, then signed the BKS delivery under its own local identity. Graph effect verification checked the authenticated verifier-run lineage. The typed evidence read followed the subject through chunk, locator, assertion and adjudication. The reverse read found the same page and locator. A mismatched edition produced zero rows. [Projection](dxr04-projection.json) · [Adjudication](dxr04-adjudication.json) · [Forward and reverse answers](dxr04-readback.json)

On Community, the first typed read exceeded its four-second deadline, its repeat succeeded, both catalog requests succeeded and both authored queries returned `READ_AUTHORITY_UNAVAILABLE`. On an independently restored Enterprise clone, a database-enforced reader was denied a write in a rolled-back probe. The bounded typed, catalog and authored queries then all returned the same locator, PDF digest and evidence role twice at revision 31. Typed and authored reads returned page 16. Catalog template QP/P-04d returned character offsets 16270 through 16331, with the end exclusive. The measurements apply to this single witness. [Community results](graph-reads.json) · [Enterprise query inputs, results and timings](enterprise-comparison.json)
