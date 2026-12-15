---
id: "pred:HAS_PORTION_WEIGHT"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_PORTION_WEIGHT"]
aliases: ["has portion weight"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:1a1b1e14f276ba1e4d1a3c1386bd5845dde908716d6819d60117da3030061e0a"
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
