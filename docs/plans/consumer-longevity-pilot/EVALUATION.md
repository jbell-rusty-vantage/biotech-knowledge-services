# Evaluate the full local mission

<a id="start"></a>

Use Eve for initial research with direct OpenAI and Anthropic roles. Use the existing KS Jev service and the OpenAI Decisions API as bounded decision steps. Allow the Codex harness to acquire an unsupported artifact, inspect the original, repair a parser output or finish a blocked integration. Attach its input, change, reason and revised score to the same case. Compare Eve-only, Eve with decision routing, and the final Codex-assisted result on a fixed snapshot. A manual result can complete a dossier while the corresponding integration stays open.

## First live decision comparison

Six prelabelled Boolean questions used the same public TruAge scenario. All three direct APIs answered one batched request each. The specialists used a threshold of 0.5. The conventional model returned structured Booleans. Gold labels stayed outside the provider requests. These six questions share one document and do not estimate general accuracy. [Inputs and gold](decision-probe.json) · [Observed responses, timings and token usage](decision-results.json) · [Reproducible probe](probe-decisions.mjs)

| Provider | Correct | Input / output tokens | Elapsed | Estimated token cost (USD) |
| --- | ---: | ---: | ---: | ---: |
| Jev 1.13 direct | 5/6 | 466 / 105 | 0.40 s | 0.0000196 |
| OpenAI Decisions, GPT-6 Luna | 5/6 | 1,028 / 0 | 1.25 s | 0.0001028 |
| GPT-6.2 Sol, Responses | 6/6 | 340 / 50 | 2.15 s | 0.0011800 |

Costs use published standard token prices and exclude infrastructure, Firecrawl, and account adjustments. In this sample the specialists cost less and consumed more input tokens. A single run gives no latency distribution or end-to-end savings. [Jev pricing](https://help.typesafe.ai/articles/5187202169-how-much-does-jev-cost) · [Decisions pricing](https://developers.openai.com/api/docs/guides/decisions) · [Sol pricing](https://developers.openai.com/api/docs/pricing)

Both specialists missed the same composite question about selecting diagnostics **and** document provenance. Jev returned 0.36 and Decisions returned 0.49. On the next run, give each candidate card a concrete description and ask separate questions about the test and the citation requirement. Include single-domain negatives, same-word wrong-edition cases and unresolved cases. Freeze a held-out set before changing any thresholds. Evaluate candidate-card recall, false negatives and the budget for uncertain decisions escalated to a conventional model. Report total tokens and total cost including escalations.

For repeated jobs submit versioned choice, score or independent binary questions through KS's existing Jev service, which provides a worker queue, job identity and usage records. Use direct TypeSafe where configured. Implement only the missing integration for OpenAI Decisions and the shared caller in KS. Use the same compact state and choices for both arms. The live probe used direct provider HTTP from the harness. Production, queue transport and Eve orchestration were outside that measurement. [KS Jev service guidance](../../../../../platform/agent-knowledge-services/skills/jev-system-one/SKILL.md) · [OpenAI API](https://developers.openai.com/api/docs/guides/decisions)

## Required measurements

| Stage | Measure and retain |
| --- | --- |
| Acquire and convert | Attempted, captured, converted and original-inspected per media type. Count missing pages, figures, transcript segments and table rows against a manually labelled sample. Save source, text and chunker hashes, provider, retry, cost and failure class. |
| Navigate and select | Per-question target card recall at k, wrong stage/route, conventional LLM calls avoided, escalation count, tokens by model, and bytes of context passed to Eve. Compare lexical, structured, specialist and conventional arms on the same candidates. |
| Enumerate diagnostic panels | By exact offer/edition, count candidate rows, independently verified named direct measurements, derived or inferred outputs, ambiguous identities, optional variants and missing rows. With an enumerated reference, report verified recall and precision; with an undisclosed denominator, publish a lower bound and the remaining disclosure gap. |
| Verify facts and summaries | Per entity class and media type, count proposed facts, mechanically resolved locators, ambiguous, missing, semantically supported, qualified, contradicted and held. Audit row/header or speaker correctness, false direct-assay claims and false clinical-benefit statements. Include claims that lack a passing locator in the denominator. |
| Ingest and retrieve | Per company, count proposed, accepted, applied, independently read back and duplicated on replay. Score both entity-to-document and claim-to-page retrieval, exact row resolution, evidence role and correct abstention. Publish cost per verified fact and per source-backed answer, with denominators. |
| Improve | Save a trace ID per error, owning module, correction, before/after and held-out regressions. Split provider/model cost, shared preparation, manual harness work and repeated calls. Distinguish measured tokens, estimated dollars and actual billing. |

The pilot's baseline for panel enumeration is already asymmetric. The atlas has **64 Advanced TruAge output records**, classified as 9 methylation-derived outputs, 11 organ-specific ages and 44 cell or phenotype proxies. InsideTracker has **49 Ultimate panel records** and **132 separate reference-catalog records**. Check all of those candidates against the dated primary documents. For Generation Lab and GlycanAge, start from the named tests and build equivalent source rosters. Never substitute a company-wide catalog or a vendor headline count for an edition-specific measured panel. [TruAge rows](../../../../docs/consumer-evidence-atlas/diagnostics-panels.csv) · [InsideTracker rows](../../../../docs/consumer-evidence-atlas/diagnostics-panel-extensions.csv) · [Agent procedure](../../../.agents/skills/biotech-schema-explore/references/document-and-panel-navigation.md#route)
