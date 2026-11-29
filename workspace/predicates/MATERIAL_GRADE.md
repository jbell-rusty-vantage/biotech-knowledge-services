---
id: "pred:MATERIAL_GRADE"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MATERIAL_GRADE"]
aliases: ["material grade"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:49b48dd5a780f7dcbd550d5c50be55dba4c6f32ba9494a234991da2e71d51059"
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
