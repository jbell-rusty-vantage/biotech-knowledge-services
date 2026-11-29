---
id: "pred:CALCULATED_SERVING_MASS_TOTAL"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CALCULATED_SERVING_MASS_TOTAL"]
aliases: ["calculated serving mass total"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:73ea214839d37ae3bb41d2c8fc319b3a99ee76b196493f8390d9a06c6ca0b449"
---
# Predicate CALCULATED_SERVING_MASS_TOTAL

| | |
| --- | --- |
| id | `pred:CALCULATED_SERVING_MASS_TOTAL` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [LabelVersion](../nodes/LabelVersion.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CALCULATED_SERVING_MASS_TOTAL`
