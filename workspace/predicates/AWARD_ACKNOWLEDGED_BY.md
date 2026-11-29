---
id: "pred:AWARD_ACKNOWLEDGED_BY"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#AWARD_ACKNOWLEDGED_BY"]
aliases: ["award acknowledged by"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c54eee00a127520021b446f912e654c5032e1dea3758ff6626db1eab9cd78e10"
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
