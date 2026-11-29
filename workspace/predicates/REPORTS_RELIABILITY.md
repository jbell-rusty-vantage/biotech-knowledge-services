---
id: "pred:REPORTS_RELIABILITY"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_RELIABILITY"]
aliases: ["reports reliability"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:3347901be4515620e9ae4868a514db6201dd6a244c5a4aa33d0296f0dc508ad2"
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
