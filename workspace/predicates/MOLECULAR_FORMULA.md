---
id: "pred:MOLECULAR_FORMULA"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MOLECULAR_FORMULA"]
aliases: ["molecular formula"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:f58c4d09e0b5e7af7bcd41d2a1d46ad261a9a3abda209b37c965d8e72147fc88"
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
