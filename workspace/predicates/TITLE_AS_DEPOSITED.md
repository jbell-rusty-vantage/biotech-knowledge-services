---
id: "pred:TITLE_AS_DEPOSITED"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#TITLE_AS_DEPOSITED"]
aliases: ["title as deposited"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:f4f5a577f904da2d8d17c96139f798893561e1430e4f00bab439ef31f3035273"
---
# Predicate TITLE_AS_DEPOSITED

| | |
| --- | --- |
| id | `pred:TITLE_AS_DEPOSITED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Publication](../nodes/Publication.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EV-05`, `Q-D3-15` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#TITLE_AS_DEPOSITED`
