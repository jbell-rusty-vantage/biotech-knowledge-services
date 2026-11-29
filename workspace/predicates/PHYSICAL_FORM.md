---
id: "pred:PHYSICAL_FORM"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PHYSICAL_FORM"]
aliases: ["physical form"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:9a6f7efd07dd01e142a77d33acb8f68505613104c95089a509a5b9370d1eb882"
---
# Predicate PHYSICAL_FORM

| | |
| --- | --- |
| id | `pred:PHYSICAL_FORM` |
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

- `release:vocabularies/predicates.yaml#PHYSICAL_FORM`
