---
id: "pred:DESIGNED_WITH_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DESIGNED_WITH_MODEL"]
aliases: ["designed with model"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:e92d73e324007aefa94753717ac380a6014727d1df30b8cdca6842af17c3c112"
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
