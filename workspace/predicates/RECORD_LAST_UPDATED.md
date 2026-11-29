---
id: "pred:RECORD_LAST_UPDATED"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RECORD_LAST_UPDATED"]
aliases: ["record last updated"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:8bfaa8547418fdb1346709f7b1f7e7d186e2a727c70296161c6d6e40ecbd1ddd"
---
# Predicate RECORD_LAST_UPDATED

| | |
| --- | --- |
| id | `pred:RECORD_LAST_UPDATED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | [Source](../nodes/Source.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-PV-05` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RECORD_LAST_UPDATED`
