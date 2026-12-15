---
id: "pred:REPORTS_RELIABILITY"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_RELIABILITY"]
aliases: ["reports reliability"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:9ec003d0e0b2d8131c6219b476789321d0bb981207da10a67bb855f1cf4a4be9"
---
# Predicate REPORTS_RELIABILITY

| | |
| --- | --- |
| id | `pred:REPORTS_RELIABILITY` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md), [AssayVersion](../nodes/AssayVersion.md) |
| object types | (none) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-DX-05`, `Q-D4-05` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (value fields) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTS_RELIABILITY`
