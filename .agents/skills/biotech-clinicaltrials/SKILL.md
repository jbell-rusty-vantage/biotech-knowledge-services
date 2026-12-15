---
name: biotech-clinicaltrials
description: Screen ClinicalTrials.gov study records for intervention identity, eligibility, registered outcomes, trial status and published-result linkage in a biotech assessment.
---

Use `trials_search` and `trial_get` from the `clinicaltrials` scope of the first-party trial-source MCP. Local equivalents are `python scripts/trial_sources.py trials-search` and `trial-get`.

- Store the exact query, field, total and every page visited. Pass the opaque next token with the same field, query and page size. Use the MCP argument `field: "intervention"` (CLI `--field intervention`) to search the registry’s intervention field. The default `term` searches broadly. Search ingredient and trade names. Read the full projected record for each candidate.
- Screen on study type, arms, actual ingredients, masking, allocation, minimum age, enrollment type, outcome and timing. Record exact versus partial intervention matches and multi-ingredient cointerventions. Carry status, last update, retrieval time, source link and raw-response digest with each judgment. An extension can have its own NCT and reuse participants from its parent.
- Separate `hasResults`, registry recruitment status and existence of a publication. A completed study can have a journal article without posted results. A registry can cite protocols and unrelated literature. Verify linkage against the report. Route unknown status or missing results to a watchlist. Compare dated history and protocol with the paper before judging an outcome change.
- The first-pass projection exposes registered primary and secondary outcomes. Deep review of posted results, eligibility text, events, documents, version history or individual outcome data requires follow-up at the linked official record.

[ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api) · [First-party command and MCP setup](../../../docs/trial-source-tools.md)
