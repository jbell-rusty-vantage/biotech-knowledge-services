# Entity and domain coverage

<a id="start"></a>

[Open the private Biotech Coverage Observatory](https://belllabs-biotech-coverage.johnoverton743.chatgpt.site)

This Biotech feature tracks breadth and evidence depth for the consumer longevity knowledge base. The first consumer is the private Codex Site. The dataset and exporter can serve the future Biotech product. A graph inventory describes exactly one environment and scope. Offline atlas files provide discovery context. [Site data and targets](../../../sites/ecosystem-coverage/dist/coverage.json) · [Snapshot exporter](../../scripts/coverage_snapshot.py)

## Session scope and stopping rule

Inventory every discoverable current product and test in the eight named companies' official catalogs. Bound this census to an explicit catalog date, geography or storefront, and capture what was inaccessible. For depth, start with one current formulation per supplement company and one test edition per diagnostics company. Enumerate every declared active ingredient, including proprietary blends and undisclosed amounts, and every publicly identifiable test member. Report identities, memberships, and unresolved rows separately. A shared compound counts once as an entity and once per supported formulation membership. A biomarker used for training, inferred from methylation or genuinely measured gets its own documented role. Functional metrics use their test protocol and unit.

Deliver eight dossiers with their census, selected item, sources and gaps. First demonstrate one repeatable local graph write and two locator-backed answers across Qualia and TruDiagnostic. Aim to complete this path for all eight. If the budget or executor stops progress, preserve eight research inventories where feasible, count exactly which dossiers reached each stage and finish the paired proof before expanding. Use 8–12 scored retrieval questions across the two domains for this mission. Prefer fewer verified records over filling ranges with guesses.

| Entity or asset | Upcoming session | Focused practitioner pilot |
| --- | ---: | ---: |
| Companies | 8 | 30–60 |
| Publicly attributable people | 4–8 | 50–150 |
| Distinct supplement formulations | 4–8 | 150–300 |
| Active compounds and materials | 12–30 | 80–160 |
| Orderable diagnostic test editions | 4 | 30–60 |
| Diagnostic modality families | 2–4 | 8–12 |
| Biomarkers and functional metrics | 40–100 | 200–400 |
| Identifiable algorithms or versions | 3–8 | 20–50 |
| Published human cases or series | Aim for 2–4 if available | 25–60 |
| Clinical or validation studies | 8–16 | 150–300 |
| Inspectable source editions | 12–24, including 2–4 sample reports | 300–600 |

All ranges are planning assumptions for two use cases, supplement recommendation appraisal and diagnostic interpretation. The study and asset categories overlap. A public sample report documents what a customer sees. A credible published human case can describe an observation. A trial or validation study can address a different evidence question. Count those units separately. For case studies, report the search and zero eligible cases if appropriate. For sample reports aim for one per selected test where publicly available. Preserve at least one major scientific or methods report and accessible source documents from both domains. Targets for number of identities never cap extraction of a selected roster.

Thirty to sixty companies implies roughly five deeply covered formulations per supplement company and two test editions per diagnostics company, with a larger share of supplement companies or a broader average catalog at the upper product target. The proposed study range allows several pieces of evidence per priority compound, test or question, with reuse across dossiers. Use counts to plan workload. Decide whether to expand from practitioner tests. On a frozen set of 40 questions, aim for at least 32 correct source-backed answers, correct handling of unavailable evidence and zero unsupported efficacy or clinical-utility conclusions. Include questions from practitioners, have them judge applicability and flag omitted questions, and stratify results by domain. This is an initial product gate and needs validation with actual users. NIH's DSLD alone covers 200,000+ current and historical labels. [NIH database scope](https://ods.od.nih.gov/Research/Dietary_Supplement_Label_Database/)

## Update the Site after each mission

Use a cumulative readback inventory for the consumer-longevity scope and target graph. Each eligible entity has a canonical stable UID, entity class, domain memberships and references to its completed depth stages. The collecting mission must resolve the references and verify their association with that identity. Keep the input ledger in ignored run storage. The exporter checks shape, uniqueness and stage order, then publishes aggregate counts. It does not independently access the graph or re-run the evidence checks. Only enumerate a class in observedTypes when the entire in-scope class was checked; an omitted class is unknown. The published graph fingerprint is derived from a non-secret stable graph identifier. Snapshot date, scope, environment and release remain visible. Use one publisher at a time.

A single JSON input example is shown below. The values describe the shape only.

```json
{
  "schema": "biotech.coverage-ledger.v1",
  "environment": "local",
  "at": "2026-11-24T20:00:00Z",
  "scope": "consumer-longevity",
  "release": "biotech-schema-v2.3.0",
  "graphRef": "local-example-graph",
  "observedTypes": ["tests"],
  "entities": [
    {"type":"tests","uid":"example-test","domains":["Diagnostics"],
     "proof":{"ingested":"example-readback","sourced":"example-locator"}}
  ]
}
```

Run from the Biotech Knowledge Services repository. Supply the full ledger for the environment and rerun the Site publication from its own checkout after checking the diff. The same environment and timestamp can be replayed idempotently. Earlier snapshots remain selectable. Inspect the reference lists and per-test verified, missing and unresolved panel counts in the mission artifacts. There is no scheduled ingestion or production database connection in this version.

```sh
python scripts/coverage_snapshot.py --ledger .scratch/consumer-longevity-pilot/coverage-ledger.json
```

[Mission handoff](../plans/consumer-longevity-pilot/NEXT-SESSION.md#start) · [Stage evaluations](../plans/consumer-longevity-pilot/EVALUATION.md#start)
