---
id: "pred:ADJUSTED_MEAN_DIFFERENCE"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ADJUSTED_MEAN_DIFFERENCE"]
aliases: ["adjusted mean difference"]
capabilities: ["get"]
cardDigest: "sha256:b34693205243b9ed4f3c6450e5e7016d685757a2716557300c8f17bee6c6f843"
---
# Predicate ADJUSTED_MEAN_DIFFERENCE

| | |
| --- | --- |
| id | `pred:ADJUSTED_MEAN_DIFFERENCE` |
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

- `release:vocabularies/predicates.yaml#ADJUSTED_MEAN_DIFFERENCE`
