---
id: "pred:ADJUDICATES_PATENT"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ADJUDICATES_PATENT"]
aliases: ["adjudicates patent"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:8f52bd734787e9595a00dd8dc7d19fb0142a27d15252684d3ca49ae85c343ecf"
---
# Predicate ADJUDICATES_PATENT

| | |
| --- | --- |
| id | `pred:ADJUDICATES_PATENT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | [Patent](../nodes/Patent.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'ADJUDICATES_PATENT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named ADJUDICATES_PATENT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ADJUDICATES_PATENT`
