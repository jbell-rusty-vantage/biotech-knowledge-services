---
id: "pred:MOLECULAR_WEIGHT"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MOLECULAR_WEIGHT"]
aliases: ["molecular weight"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:3f1594c3350fd27509ae063da248bf0212a4a112ad0ee20a3628153dade0d934"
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
