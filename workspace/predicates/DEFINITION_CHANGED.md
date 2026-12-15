---
id: "pred:DEFINITION_CHANGED"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DEFINITION_CHANGED"]
aliases: ["definition changed"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:68b296592cd7e2d7b9cc9654b7b84f6d0c8c823737037dbd77ded4e95fd0bc0c"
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
