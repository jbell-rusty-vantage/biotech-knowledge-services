---
id: "pred:REPORTS_EFFECT_SIZE"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_EFFECT_SIZE"]
aliases: ["reports effect size"]
capabilities: ["get"]
cardDigest: "sha256:e2ebfb4c318b22870d9ae9957cc91b74a22fc0ea205acbca315d55d659d8d33b"
---
# Predicate REPORTS_EFFECT_SIZE

| | |
| --- | --- |
| id | `pred:REPORTS_EFFECT_SIZE` |
| kind | **retired** |
| route | **retired** |
| status | retired-by:MD-X-03 |
| registrar | [D3](../modules/D3.md) |
| subject types | [StudyResult](../nodes/StudyResult.md) |
| object types | (none) |
| literal forms | `valueNumber`, `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

Retired (retired-by:MD-X-03). Ingest rejects it. Replaced by: `StudyResult.estimate (FIELD predicate of the D3 result model)`.

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTS_EFFECT_SIZE`
