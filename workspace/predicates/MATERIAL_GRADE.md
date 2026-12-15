---
id: "pred:MATERIAL_GRADE"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MATERIAL_GRADE"]
aliases: ["material grade"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:f847c5ddf0e59dd7e23041a272bb36b092a2394e84c5a5e407ab37627b388bc2"
---
# Predicate MATERIAL_GRADE

| | |
| --- | --- |
| id | `pred:MATERIAL_GRADE` |
| kind | **field** |
| route | **field** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

FIELD predicate: an Assertion certifying a node field; the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MATERIAL_GRADE`
