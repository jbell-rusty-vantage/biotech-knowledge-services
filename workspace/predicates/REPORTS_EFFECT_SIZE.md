---
id: "pred:REPORTS_EFFECT_SIZE"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_EFFECT_SIZE"]
aliases: ["reports effect size"]
capabilities: ["get"]
cardDigest: "sha256:3125124fc0d7e8ae3adcd928b830908693e0f7a23b0c978bc3eec332b1251ff2"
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
