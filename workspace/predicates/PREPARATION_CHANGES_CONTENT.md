---
id: "pred:PREPARATION_CHANGES_CONTENT"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PREPARATION_CHANGES_CONTENT"]
aliases: ["preparation changes content"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:4ca569f4bf8b134e3b026d2fd3fde8753092df8371a63a37557b879299c2b395"
---
# Predicate PREPARATION_CHANGES_CONTENT

| | |
| --- | --- |
| id | `pred:PREPARATION_CHANGES_CONTENT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Constituent](../nodes/Constituent.md) |
| literal forms | `valueNumber`, `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-02` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, `valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PREPARATION_CHANGES_CONTENT`
