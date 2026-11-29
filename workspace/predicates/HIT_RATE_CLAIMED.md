---
id: "pred:HIT_RATE_CLAIMED"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HIT_RATE_CLAIMED"]
aliases: ["hit rate claimed"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:07de45eb60a19ab6f5a13219f62dd387f295aa0241081aa0dd9dfaa723fcc0d7"
---
# Predicate HIT_RATE_CLAIMED

| | |
| --- | --- |
| id | `pred:HIT_RATE_CLAIMED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md), [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms | `valueNumber` (fraction 0..1) |
| qualifiers | `assayKind`, `targetCount`, `denominatorText`, `thresholdText` |
| aliases | (none) |
| questions | `Q-D14-02`, `Q-D14-04` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit fraction 0..1) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HIT_RATE_CLAIMED`
