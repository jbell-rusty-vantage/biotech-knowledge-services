---
id: "pred:IN_FOOD_CATEGORY"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#IN_FOOD_CATEGORY"]
aliases: ["in food category"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:2e1114af4a198dfa7d94df47361de3c1743dbfcdb11247d201e50272f043918c"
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
