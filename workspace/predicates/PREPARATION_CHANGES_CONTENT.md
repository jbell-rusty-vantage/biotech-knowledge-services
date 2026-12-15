---
id: "pred:PREPARATION_CHANGES_CONTENT"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PREPARATION_CHANGES_CONTENT"]
aliases: ["preparation changes content"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:28f8f8d9b41a5ebb2861e830a3808935b2657e6cd901b97c6ddb2317d741d0cf"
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
