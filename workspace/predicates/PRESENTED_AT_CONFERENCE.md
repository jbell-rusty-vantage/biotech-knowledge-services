---
id: "pred:PRESENTED_AT_CONFERENCE"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PRESENTED_AT_CONFERENCE"]
aliases: ["presented at conference"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:797377b739a08f15eba4847f73f8319b4d61cc45703427464faca0b0e16658c5"
---
# Predicate PRESENTED_AT_CONFERENCE

| | |
| --- | --- |
| id | `pred:PRESENTED_AT_CONFERENCE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | [Channel](../nodes/Channel.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-25` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'PRESENTED_AT_CONFERENCE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named PRESENTED_AT_CONFERENCE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PRESENTED_AT_CONFERENCE`
