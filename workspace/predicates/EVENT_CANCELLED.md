---
id: "pred:EVENT_CANCELLED"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_CANCELLED"]
aliases: ["event cancelled"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:d87e5f56396162867b4fe1873b0618615f89dd04c0d183050ebf919be983144d"
---
# Predicate EVENT_CANCELLED

| | |
| --- | --- |
| id | `pred:EVENT_CANCELLED` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-TM-03`, `Q-D13-11` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_CANCELLED'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_CANCELLED.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_CANCELLED`
