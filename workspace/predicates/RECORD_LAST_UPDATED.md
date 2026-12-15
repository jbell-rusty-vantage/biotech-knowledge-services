---
id: "pred:RECORD_LAST_UPDATED"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RECORD_LAST_UPDATED"]
aliases: ["record last updated"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:3681233f14db352b055b1f9889f025de1fb11ca8ff0c77bc12a8a0a25fec1d0a"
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
