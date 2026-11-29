---
id: "pred:CHANGE_DIFFERENCE"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CHANGE_DIFFERENCE"]
aliases: ["change difference"]
capabilities: ["get"]
cardDigest: "sha256:729cf82a271c36f9292d9742f2ab5b4c76382fe9fb65cc1aa216425dddea007c"
---
# Predicate CHANGE_DIFFERENCE

| | |
| --- | --- |
| id | `pred:CHANGE_DIFFERENCE` |
| kind | **retired** |
| route | **retired** |
| status | retired-by:MD-X-03 |
| registrar | [D3](../modules/D3.md) |
| subject types | [StudyResult](../nodes/StudyResult.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

Retired (retired-by:MD-X-03). Ingest rejects it. Replaced by: `StudyResult.estimate (FIELD predicate of the D3 result model)`.

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CHANGE_DIFFERENCE`
