---
id: "pred:MOLECULAR_FORMULA"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MOLECULAR_FORMULA"]
aliases: ["molecular formula"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:a2efc2486df730e23da4a6558f5ad62127f5aec431a03889fd1e0c3b55860d8f"
---
# Predicate MOLECULAR_FORMULA

| | |
| --- | --- |
| id | `pred:MOLECULAR_FORMULA` |
| kind | **field** |
| route | **field** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

FIELD predicate: an Assertion certifying a node field (`ChemicalSubstance.molecularFormula`); the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MOLECULAR_FORMULA`
