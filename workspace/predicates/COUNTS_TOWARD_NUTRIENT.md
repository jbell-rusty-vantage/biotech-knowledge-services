---
id: "pred:COUNTS_TOWARD_NUTRIENT"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#COUNTS_TOWARD_NUTRIENT"]
aliases: ["counts toward nutrient"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:4853351f6a1a678fc61c6374aa608e139504861258ee3f4a2bb50d1088d017c7"
---
# Predicate COUNTS_TOWARD_NUTRIENT

| | |
| --- | --- |
| id | `pred:COUNTS_TOWARD_NUTRIENT` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | [Constituent](../nodes/Constituent.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-03`, `Q-D1-04`, `Q-D1-19`, `Q-D1-22`, `Q-D1-28` |

## Typed edge or Assertion only

A typed edge exists: [COUNTS_TOWARD_NUTRIENT](../relationships/COUNTS_TOWARD_NUTRIENT.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'COUNTS_TOWARD_NUTRIENT'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#COUNTS_TOWARD_NUTRIENT`
