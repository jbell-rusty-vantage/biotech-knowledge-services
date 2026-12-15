---
id: "pred:IN_FOOD_CATEGORY"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#IN_FOOD_CATEGORY"]
aliases: ["in food category"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:bb95609630a61a0dc00c11701f1ac7fa83c3c13ccdcd6913c8d37ba9523cd5ec"
---
# Predicate IN_FOOD_CATEGORY

| | |
| --- | --- |
| id | `pred:IN_FOOD_CATEGORY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md), [Product](../nodes/Product.md) |
| object types | [FoodCategory](../nodes/FoodCategory.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-08`, `Q-D12-14`, `Q-D12-15`, `Q-D12-26`, `Q-D12-28`, `Q-D12-31` |

## Typed edge or Assertion only

A typed edge exists: [IN_FOOD_CATEGORY](../relationships/IN_FOOD_CATEGORY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'IN_FOOD_CATEGORY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#IN_FOOD_CATEGORY`
