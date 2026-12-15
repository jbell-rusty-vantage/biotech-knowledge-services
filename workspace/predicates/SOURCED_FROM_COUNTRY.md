---
id: "pred:SOURCED_FROM_COUNTRY"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#SOURCED_FROM_COUNTRY"]
aliases: ["sourced from country"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:5bc3e2b1b8431854044a99f0b75830bf08639f7d8b68fac2315c761820f463a1"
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
