---
id: "pred:PARTICIPATES_IN"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PARTICIPATES_IN"]
aliases: ["participates in"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:a5cf982089f41c7d927813120072688194157c3f261b71a3516479d477f1182c"
---
# Predicate PARTICIPATES_IN

| | |
| --- | --- |
| id | `pred:PARTICIPATES_IN` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [MolecularEntity](../nodes/MolecularEntity.md) |
| object types | [Mechanism](../nodes/Mechanism.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-MX-01`, `Q-D1-08`, `Q-D2-02`, `Q-D2-03`, `Q-D2-08`, `Q-D2-11`, `Q-D2-13`, `Q-D2-14`, `Q-D2-19`, `Q-D2-26`, `Q-D4-01`, `Q-D4-17` |

## Typed edge or Assertion only

A typed edge exists: [PARTICIPATES_IN](../relationships/PARTICIPATES_IN.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'PARTICIPATES_IN'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PARTICIPATES_IN`
