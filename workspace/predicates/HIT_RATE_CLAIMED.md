---
id: "pred:HIT_RATE_CLAIMED"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HIT_RATE_CLAIMED"]
aliases: ["hit rate claimed"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:4229695fba2dc4c250fae22de9961a4f5e57b7ccd011e192744441907b56aea1"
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
