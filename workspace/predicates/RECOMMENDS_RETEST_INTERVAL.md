---
id: "pred:RECOMMENDS_RETEST_INTERVAL"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RECOMMENDS_RETEST_INTERVAL"]
aliases: ["recommends retest interval"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:be8099ac523b6d3dfd011d7e013169a42239b8c839053e5f7c33df4db9416a86"
---
# Predicate RECOMMENDS_RETEST_INTERVAL

| | |
| --- | --- |
| id | `pred:RECOMMENDS_RETEST_INTERVAL` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [LabTest](../nodes/LabTest.md), [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D4-05` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RECOMMENDS_RETEST_INTERVAL`
