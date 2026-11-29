---
id: "pred:INTERACTS_WITH"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INTERACTS_WITH"]
aliases: ["interacts with"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:52afcacc89a10c556ba32492b3f86c2884518e9d7dc587e674e1b307436d3c5b"
---
# Predicate INTERACTS_WITH

| | |
| --- | --- |
| id | `pred:INTERACTS_WITH` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [FoodCategory](../nodes/FoodCategory.md) |
| object types | [Intervention](../nodes/Intervention.md) |
| literal forms | `valueString` |
| qualifiers | `e.g.`, `exposureChange`, `mechanism`, `never`, `population`, `stance`, `window` · required `population` |
| aliases | (none) |
| questions | `Q-D12-16`, `Q-D5-02`, `Q-D5-03`, `Q-D5-04`, `Q-D5-05`, `Q-D5-11`, `Q-D5-19`, `Q-D5-21`, `Q-D5-24`, `Q-D5-26`, `Q-D5-27` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INTERACTS_WITH`
