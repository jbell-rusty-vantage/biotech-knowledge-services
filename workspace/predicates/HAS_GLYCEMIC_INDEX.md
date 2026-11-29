---
id: "pred:HAS_GLYCEMIC_INDEX"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_GLYCEMIC_INDEX"]
aliases: ["has glycemic index"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:b3247388e1c667c4d46014041253a303dc8f1c977920d9dc28de225d4c4f23ad"
---
# Predicate HAS_GLYCEMIC_INDEX

| | |
| --- | --- |
| id | `pred:HAS_GLYCEMIC_INDEX` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-08` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_GLYCEMIC_INDEX`
