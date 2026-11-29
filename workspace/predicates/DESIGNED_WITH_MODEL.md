---
id: "pred:DESIGNED_WITH_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DESIGNED_WITH_MODEL"]
aliases: ["designed with model"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:db9032e9efa25df8b2274ad0f79d9123a2b67e0b7a9640d3ee8017becb92d4cf"
---
# Predicate DESIGNED_WITH_MODEL

| | |
| --- | --- |
| id | `pred:DESIGNED_WITH_MODEL` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [MolecularEntity](../nodes/MolecularEntity.md), [Intervention](../nodes/Intervention.md) |
| object types | [ModelVersion](../nodes/ModelVersion.md) |
| literal forms | (none) |
| qualifiers | `contributionStage` · required `contributionStage` |
| aliases | (none) |
| questions | `Q-D14-02` |

## Typed edge or Assertion only

A typed edge exists: [DESIGNED_WITH_MODEL](../relationships/DESIGNED_WITH_MODEL.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DESIGNED_WITH_MODEL'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DESIGNED_WITH_MODEL`
