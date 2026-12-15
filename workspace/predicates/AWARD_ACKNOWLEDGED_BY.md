---
id: "pred:AWARD_ACKNOWLEDGED_BY"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#AWARD_ACKNOWLEDGED_BY"]
aliases: ["award acknowledged by"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:599d229f5771bd77dd23a77b93fcbfa6f9e0c8b6773308dcc38a0abbdacd86d3"
---
# Predicate AWARD_ACKNOWLEDGED_BY

| | |
| --- | --- |
| id | `pred:AWARD_ACKNOWLEDGED_BY` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Award](../nodes/Award.md) |
| object types | [Source](../nodes/Source.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'AWARD_ACKNOWLEDGED_BY'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named AWARD_ACKNOWLEDGED_BY.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#AWARD_ACKNOWLEDGED_BY`
