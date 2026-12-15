---
name: biotech-trial-reference
description: Open a numbered citation in a locally inspected biotech trial report and identify where the authors used it, its screening role, and any correction or follow-up.
---

Use the report version and printed bibliography identifier together. For Jensen reference 23, send `{"report":"PMC9675477","entry":"B23"}` to `trial_reference_open`. A successful lookup returns the citing snapshot hash, bibliography path, in-text occurrences, cited PMID and a reviewer classification. The author’s citation and the reviewer’s appraisal have different origins. Follow the cited paper if the reader asks whether it supports the claim.

Use `basis` and the optional end path when an occurrence belongs to a printed range. Retain each incoming location when a paper is cited more than once. A cited publication may describe a method, contextual observation, correction or independent trial. A citation alone cannot establish cohort identity, efficacy or an inclusion decision.

A missing report means the local catalog lacks that report. A missing entry is scoped to the indicated ledger version. The public pilot has one Jensen ledger. See [local HTTP and MCP setup](../../../docs/plans/consumer-longevity-pilot/trial-browser/README.md).
