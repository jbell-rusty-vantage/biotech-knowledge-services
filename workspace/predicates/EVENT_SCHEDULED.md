---
id: "pred:EVENT_SCHEDULED"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_SCHEDULED"]
aliases: ["event scheduled"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c6752c0452f2773d70fda8fc524b65ee3e5ec92b564861ec2131836cca5f8cc2"
---
# Predicate EVENT_SCHEDULED

| | |
| --- | --- |
| id | `pred:EVENT_SCHEDULED` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-TM-03`, `Q-D13-11` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_SCHEDULED'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_SCHEDULED.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_SCHEDULED`
