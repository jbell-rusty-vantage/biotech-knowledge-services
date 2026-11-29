---
id: "pred:LISTING_COVERS_FACILITY_OF"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#LISTING_COVERS_FACILITY_OF"]
aliases: ["listing covers facility of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:2fb703f23a1892b7875cc98fed5ce5022a2db96c3e261394c6e7c6863da63ef3"
---
# Predicate LISTING_COVERS_FACILITY_OF

| | |
| --- | --- |
| id | `pred:LISTING_COVERS_FACILITY_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-MF-06` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'LISTING_COVERS_FACILITY_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named LISTING_COVERS_FACILITY_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#LISTING_COVERS_FACILITY_OF`
