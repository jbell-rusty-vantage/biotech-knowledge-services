---
id: "pred:ASSIGNS_LIKELIHOOD_SCORE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ASSIGNS_LIKELIHOOD_SCORE"]
aliases: ["assigns likelihood score"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:5f476018a159f9a6d35813ab1c6ea84d254781ea25d21580bd94b59782b69ded"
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
