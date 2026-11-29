---
id: "pred:SOURCED_FROM_COUNTRY"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#SOURCED_FROM_COUNTRY"]
aliases: ["sourced from country"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:718956ba9d1c88c3a0f02116909ed456d0a07fefbe7a8fdb7596757a946725a6"
---
# Predicate SOURCED_FROM_COUNTRY

| | |
| --- | --- |
| id | `pred:SOURCED_FROM_COUNTRY` |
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

- `release:vocabularies/predicates.yaml#SOURCED_FROM_COUNTRY`
