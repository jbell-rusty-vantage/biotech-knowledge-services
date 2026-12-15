---
id: "pred:DOSAGE_FORM"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DOSAGE_FORM"]
aliases: ["dosage form"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:5d81759c1d20dbe15e1d86d35ab6721e0ed10aa51da52a62c875027b70124477"
---
# Predicate DOSAGE_FORM

| | |
| --- | --- |
| id | `pred:DOSAGE_FORM` |
| kind | **field** |
| route | **field** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [InterventionComponent](../nodes/InterventionComponent.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

FIELD predicate: an Assertion certifying a node field (`InterventionComponent.dosageForm`); the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DOSAGE_FORM`
