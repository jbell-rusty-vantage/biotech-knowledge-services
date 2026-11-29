---
id: "pred:HAS_RECIPE_INGREDIENT"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_RECIPE_INGREDIENT"]
aliases: ["has recipe ingredient","PREPARED_WITH","prepared with"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:03915dd618ff4d0a8ce087a023f4e5c4b3bec93aabb1304c9b081760e40f292d"
---
# Predicate HAS_RECIPE_INGREDIENT

| | |
| --- | --- |
| id | `pred:HAS_RECIPE_INGREDIENT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md), [Product](../nodes/Product.md) |
| object types | [FoodItem](../nodes/FoodItem.md) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | [PREPARED_WITH](PREPARED_WITH.md) |
| questions | `Q-D12-05` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_RECIPE_INGREDIENT`
