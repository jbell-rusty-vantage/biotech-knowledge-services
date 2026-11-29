---
id: "pred:CITES_AS_EVIDENCE"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CITES_AS_EVIDENCE"]
aliases: ["cites as evidence"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:68a0ea19220acc8da2b3988347457bba0f20947c2cb25d892b13dc0d66d335cd"
---
# Predicate CITES_AS_EVIDENCE

| | |
| --- | --- |
| id | `pred:CITES_AS_EVIDENCE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | [RegulatoryRecord](../nodes/RegulatoryRecord.md), [Study](../nodes/Study.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D8-15` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CITES_AS_EVIDENCE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CITES_AS_EVIDENCE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CITES_AS_EVIDENCE`
