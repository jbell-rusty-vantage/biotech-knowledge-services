---
id: "pred:HAS_HAZARD_CLASSIFICATION"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_HAZARD_CLASSIFICATION"]
aliases: ["has hazard classification"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:2f1a23109458892838def3acdc76c6ae6fcc186f102c9cf4a02c0f6e48e6d647"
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
