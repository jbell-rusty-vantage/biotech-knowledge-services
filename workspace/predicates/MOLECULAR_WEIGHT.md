---
id: "pred:MOLECULAR_WEIGHT"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MOLECULAR_WEIGHT"]
aliases: ["molecular weight"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:ac6ca664c2735529be8ebdfb2847687462773b11e80887d10c3089da34b39d0c"
---
# Predicate MOLECULAR_WEIGHT

| | |
| --- | --- |
| id | `pred:MOLECULAR_WEIGHT` |
| kind | **field** |
| route | **field** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-01` |

## Typed edge or Assertion only

FIELD predicate: an Assertion certifying a node field (`ChemicalSubstance.molecularWeight`); the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MOLECULAR_WEIGHT`
