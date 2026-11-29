---
id: "pred:PLANT_PART"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PLANT_PART"]
aliases: ["plant part"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:9f94e27259d72ec6db6986e7b9610d0bf4a8d98cbf6e664e3906bd96dfe0ad1c"
---
# Predicate PLANT_PART

| | |
| --- | --- |
| id | `pred:PLANT_PART` |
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

- `release:vocabularies/predicates.yaml#PLANT_PART`
