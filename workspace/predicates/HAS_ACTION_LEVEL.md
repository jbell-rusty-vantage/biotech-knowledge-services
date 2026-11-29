---
id: "pred:HAS_ACTION_LEVEL"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_ACTION_LEVEL"]
aliases: ["has action level"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:6ce68a399235475c7683df2171dc6619b1e5a5baca5ba2e5dffb7e81745d6056"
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
