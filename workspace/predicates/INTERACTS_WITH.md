---
id: "pred:INTERACTS_WITH"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INTERACTS_WITH"]
aliases: ["interacts with"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:f9c940563fe0c94cbcc8d3b1b0575b51db7d5544c756a0734ce767ce3c7398b2"
---
# Predicate INTERACTS_WITH

| | |
| --- | --- |
| id | `pred:INTERACTS_WITH` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [FoodCategory](../nodes/FoodCategory.md) |
| object types | [Intervention](../nodes/Intervention.md) |
| literal forms | `valueString` |
| qualifiers | `e.g.`, `exposureChange`, `mechanism`, `never`, `population`, `stance`, `window` · required `population` |
| aliases | (none) |
| questions | `Q-D12-16`, `Q-D5-02`, `Q-D5-03`, `Q-D5-04`, `Q-D5-05`, `Q-D5-11`, `Q-D5-19`, `Q-D5-21`, `Q-D5-24`, `Q-D5-26`, `Q-D5-27` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INTERACTS_WITH`
