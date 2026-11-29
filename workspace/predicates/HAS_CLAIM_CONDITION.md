---
id: "pred:HAS_CLAIM_CONDITION"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_CLAIM_CONDITION"]
aliases: ["has claim condition"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:9d5dbb7cd60d958cb3ecd5db6b774154faad2ca5674ba4e61d569ffc8d011ed7"
---
# Predicate HAS_CLAIM_CONDITION

| | |
| --- | --- |
| id | `pred:HAS_CLAIM_CONDITION` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [Claim](../nodes/Claim.md), [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-18` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_CLAIM_CONDITION`
