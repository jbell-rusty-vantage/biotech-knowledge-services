---
id: "pred:PATTERN_COMPONENT"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PATTERN_COMPONENT"]
aliases: ["pattern component"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:6ddb6a011dcf6a2a63cddf5240bbbbcab0b6bb5d24b7e34a37406d6850e02af3"
---
# Predicate PATTERN_COMPONENT

| | |
| --- | --- |
| id | `pred:PATTERN_COMPONENT` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [DietaryPattern](../nodes/DietaryPattern.md) |
| object types | [Constituent](../nodes/Constituent.md), [FoodCategory](../nodes/FoodCategory.md), [FoodItem](../nodes/FoodItem.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-08`, `Q-D12-11`, `Q-D12-23`, `Q-D12-25` |

## Typed edge or Assertion only

A typed edge exists: [PATTERN_COMPONENT](../relationships/PATTERN_COMPONENT.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'PATTERN_COMPONENT'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PATTERN_COMPONENT`
