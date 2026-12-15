---
id: "pred:EVENT_OCCURRED"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_OCCURRED"]
aliases: ["event occurred"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:535078dcc924fe022d25b4627772846d07dc0e1123d6b818e7256d4028a1d3fd"
---
# Predicate EVENT_OCCURRED

| | |
| --- | --- |
| id | `pred:EVENT_OCCURRED` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EV-05`, `CQ-TM-01`, `CQ-TM-03`, `Q-D13-11`, `Q-D13-22` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_OCCURRED'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_OCCURRED.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_OCCURRED`
