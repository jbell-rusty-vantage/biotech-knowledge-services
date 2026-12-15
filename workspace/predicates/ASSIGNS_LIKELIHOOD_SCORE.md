---
id: "pred:ASSIGNS_LIKELIHOOD_SCORE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ASSIGNS_LIKELIHOOD_SCORE"]
aliases: ["assigns likelihood score"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:32a96054c5703ff027ecd621b433c75108fb14217c32cc906ea4aef5d4cb7904"
---
# Predicate ASSIGNS_LIKELIHOOD_SCORE

| | |
| --- | --- |
| id | `pred:ASSIGNS_LIKELIHOOD_SCORE` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-24`, `Q-D10-07` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ASSIGNS_LIKELIHOOD_SCORE`
