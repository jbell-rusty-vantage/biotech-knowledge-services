---
id: "pred:PHYSICAL_FORM"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PHYSICAL_FORM"]
aliases: ["physical form"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:a653b3aae9c326a602b0d43d4d703ac2f7e25fa44f3ad31a05cc694dec90dfeb"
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
