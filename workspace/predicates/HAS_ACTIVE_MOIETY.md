---
id: "pred:HAS_ACTIVE_MOIETY"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_ACTIVE_MOIETY"]
aliases: ["has active moiety"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:cad4c53033c0b844f60f12e8336dfbe7e3160ffc4573d9f0ca14ffc79b960cb4"
---
# Predicate HAS_ACTIVE_MOIETY

| | |
| --- | --- |
| id | `pred:HAS_ACTIVE_MOIETY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-01`, `Q-D1-03`, `Q-D1-04`, `Q-D1-05`, `Q-D1-24`, `Q-D10-07`, `Q-D10-11`, `Q-D11-09` |

## Typed edge or Assertion only

A typed edge exists: [HAS_ACTIVE_MOIETY](../relationships/HAS_ACTIVE_MOIETY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'HAS_ACTIVE_MOIETY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_ACTIVE_MOIETY`
