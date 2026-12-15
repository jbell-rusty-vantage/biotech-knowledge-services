---
id: "pred:EXTRACT_RATIO"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#EXTRACT_RATIO"]
aliases: ["extract ratio"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:bbab82f93bcc90ed0facf34b3d00ebe65f58bcd6bec534823d6eb636b9c440d2"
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
