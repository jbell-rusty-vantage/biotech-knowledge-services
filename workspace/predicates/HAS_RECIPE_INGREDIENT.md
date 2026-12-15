---
id: "pred:HAS_RECIPE_INGREDIENT"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_RECIPE_INGREDIENT"]
aliases: ["has recipe ingredient","PREPARED_WITH","prepared with"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:48f4ea36c6f0b9b02dc7362db7806b6ae3649d2085dcc4d6507a1588cf01063c"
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
