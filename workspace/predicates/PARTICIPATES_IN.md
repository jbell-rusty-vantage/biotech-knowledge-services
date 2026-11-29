---
id: "pred:PARTICIPATES_IN"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PARTICIPATES_IN"]
aliases: ["participates in"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:985db4dfb4bfed3f4aa12b9385335cf59975045cbce2e38329969c0e47c4f5ce"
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
