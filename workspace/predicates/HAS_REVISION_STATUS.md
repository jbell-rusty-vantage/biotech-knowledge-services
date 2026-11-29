---
id: "pred:HAS_REVISION_STATUS"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_REVISION_STATUS"]
aliases: ["has revision status"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:296d0a4fe50798d7d44f75b809007c5d883c5ad42172034427b4618ab45e6174"
---
# Predicate HAS_REVISION_STATUS

| | |
| --- | --- |
| id | `pred:HAS_REVISION_STATUS` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | [Source](../nodes/Source.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EV-05`, `CQ-MX-05`, `CQ-TM-02`, `Q-D12-09`, `Q-D12-10`, `Q-K-17`, `Q-K-22` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_REVISION_STATUS`
