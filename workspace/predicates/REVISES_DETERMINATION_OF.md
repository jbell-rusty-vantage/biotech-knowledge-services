---
id: "pred:REVISES_DETERMINATION_OF"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REVISES_DETERMINATION_OF"]
aliases: ["revises determination of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:2861672dea4f34df419986d3b61f3433554d414e7e5ab2e959e4108794825397"
---
# Predicate REVISES_DETERMINATION_OF

| | |
| --- | --- |
| id | `pred:REVISES_DETERMINATION_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'REVISES_DETERMINATION_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named REVISES_DETERMINATION_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REVISES_DETERMINATION_OF`
