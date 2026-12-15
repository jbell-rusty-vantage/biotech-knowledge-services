---
id: "pred:EVENT_ANNOUNCED"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_ANNOUNCED"]
aliases: ["event announced"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:8792d846faefe92bdbb8d4d2374a8880448566c8482c3d4cb1985124c1274f94"
---
# Predicate EVENT_ANNOUNCED

| | |
| --- | --- |
| id | `pred:EVENT_ANNOUNCED` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-TM-03`, `Q-D13-22` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_ANNOUNCED'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_ANNOUNCED.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_ANNOUNCED`
