---
id: "pred:RECALL_STATUS"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RECALL_STATUS"]
aliases: ["recall status"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:2a176d6260dcd7daae53003540a50da8b304716fd07f49584bbb46cda5c0d5c8"
---
# Predicate RECALL_STATUS

| | |
| --- | --- |
| id | `pred:RECALL_STATUS` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | (none) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D8-04` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (value fields) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RECALL_STATUS`
