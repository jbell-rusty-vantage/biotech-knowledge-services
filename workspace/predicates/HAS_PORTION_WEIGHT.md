---
id: "pred:HAS_PORTION_WEIGHT"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_PORTION_WEIGHT"]
aliases: ["has portion weight"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:76892a5fe0acfaa84bbac982aa5551bd4a268bab5d777af6ae7b520e3f64f4a7"
---
# Predicate HAS_PORTION_WEIGHT

| | |
| --- | --- |
| id | `pred:HAS_PORTION_WEIGHT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-01`, `Q-D12-04`, `Q-D12-19`, `Q-D12-21` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_PORTION_WEIGHT`
