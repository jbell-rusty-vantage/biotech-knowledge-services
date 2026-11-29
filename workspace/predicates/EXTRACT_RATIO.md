---
id: "pred:EXTRACT_RATIO"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#EXTRACT_RATIO"]
aliases: ["extract ratio"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:83cf7609a4af9f5d5aab9e6e7fa67d20f577d08695e069a0fdc14b78f62b575a"
---
# Predicate EXTRACT_RATIO

| | |
| --- | --- |
| id | `pred:EXTRACT_RATIO` |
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

- `release:vocabularies/predicates.yaml#EXTRACT_RATIO`
