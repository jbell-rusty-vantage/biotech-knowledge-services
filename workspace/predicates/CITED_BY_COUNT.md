---
id: "pred:CITED_BY_COUNT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CITED_BY_COUNT"]
aliases: ["cited by count"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:8b9390bf2f5d883e283072790b7e4a6608fc7b1a9df820875dcddc7755491f60"
---
# Predicate CITED_BY_COUNT

| | |
| --- | --- |
| id | `pred:CITED_BY_COUNT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Publication](../nodes/Publication.md) |
| object types | (none) |
| literal forms | `valueNumber` ({citations}) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D3-15` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit {citations}) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CITED_BY_COUNT`
