---
id: "pred:ISSUED_AT"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ISSUED_AT"]
aliases: ["issued at"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:659df2d7a1f9d971c8a24fcb917521a513480fcf6963b10d12dbd855426222fe"
---
# Predicate ISSUED_AT

| | |
| --- | --- |
| id | `pred:ISSUED_AT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | (none) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D8-01` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (value fields) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ISSUED_AT`
