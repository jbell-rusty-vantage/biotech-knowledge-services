---
id: "pred:DERIVED_FROM_ALGORITHM_VERSION"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DERIVED_FROM_ALGORITHM_VERSION"]
aliases: ["derived from algorithm version"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:f5bfc01dbcc57f3127b8bce76d326facfdd58fdbff4e93998568ec965e7b0da3"
---
# Predicate DERIVED_FROM_ALGORITHM_VERSION

| | |
| --- | --- |
| id | `pred:DERIVED_FROM_ALGORITHM_VERSION` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md) |
| object types | [AlgorithmVersion](../nodes/AlgorithmVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-DX-04`, `Q-D4-06`, `Q-D4-20` |

## Typed edge or Assertion only

A typed edge exists: [DERIVED_FROM_ALGORITHM_VERSION](../relationships/DERIVED_FROM_ALGORITHM_VERSION.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DERIVED_FROM_ALGORITHM_VERSION'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DERIVED_FROM_ALGORITHM_VERSION`
