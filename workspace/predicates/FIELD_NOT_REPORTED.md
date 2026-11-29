---
id: "pred:FIELD_NOT_REPORTED"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#FIELD_NOT_REPORTED"]
aliases: ["field not reported"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:d26d2ec81da8e44ce986f3f23cc9d46ce9828a3a718d6def6cc99eb5188be146"
---
# Predicate FIELD_NOT_REPORTED

| | |
| --- | --- |
| id | `pred:FIELD_NOT_REPORTED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md), [AssayVersion](../nodes/AssayVersion.md), [LabelVersion](../nodes/LabelVersion.md), [Metric](../nodes/Metric.md), [Source](../nodes/Source.md), [Study](../nodes/Study.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-04`, `Q-D4-04` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FIELD_NOT_REPORTED`
