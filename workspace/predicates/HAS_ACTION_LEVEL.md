---
id: "pred:HAS_ACTION_LEVEL"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_ACTION_LEVEL"]
aliases: ["has action level"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:4ced1c2626c6234606e5993fb095786da2710ccb2ceea238ed29eeae2105ed77"
---
# Predicate HAS_ACTION_LEVEL

| | |
| --- | --- |
| id | `pred:HAS_ACTION_LEVEL` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | [FoodCategory](../nodes/FoodCategory.md), [FoodItem](../nodes/FoodItem.md) |
| literal forms | `valueNumber` (unitCode) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-06`, `Q-D12-18` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit unitCode) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_ACTION_LEVEL`
