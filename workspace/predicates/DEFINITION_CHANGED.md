---
id: "pred:DEFINITION_CHANGED"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DEFINITION_CHANGED"]
aliases: ["definition changed"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:ef166437086b634b1fcf3a7eb8288744c89e775c4436839dff98f998146588dc"
---
# Predicate DEFINITION_CHANGED

| | |
| --- | --- |
| id | `pred:DEFINITION_CHANGED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md), [Metric](../nodes/Metric.md) |
| object types | (none) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-DX-09`, `Q-D4-23` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (value fields) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DEFINITION_CHANGED`
