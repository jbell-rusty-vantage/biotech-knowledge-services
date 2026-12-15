---
id: "pred:HAS_HAZARD_CLASSIFICATION"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_HAZARD_CLASSIFICATION"]
aliases: ["has hazard classification"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:27e6284e4ee50d6c4aa696007d4e0cd4041e744ecb1a096d67ea3f5486f7c072"
---
# Predicate HAS_HAZARD_CLASSIFICATION

| | |
| --- | --- |
| id | `pred:HAS_HAZARD_CLASSIFICATION` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodCategory](../nodes/FoodCategory.md), [FoodItem](../nodes/FoodItem.md) |
| object types | (none) |
| literal forms | `valueNumber`, `valueString` (unitCode %) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-08`, `Q-D12-15` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, `valueString`, unit unitCode %) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_HAZARD_CLASSIFICATION`
