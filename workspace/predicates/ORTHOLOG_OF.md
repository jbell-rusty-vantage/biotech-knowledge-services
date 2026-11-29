---
id: "pred:ORTHOLOG_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ORTHOLOG_OF"]
aliases: ["ortholog of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:d4f2a773f31792abc65f25c9972dccfa531f987201a64c7e4b397477f7a86db1"
---
# Predicate ORTHOLOG_OF

| | |
| --- | --- |
| id | `pred:ORTHOLOG_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [MolecularEntity](../nodes/MolecularEntity.md) |
| object types | [MolecularEntity](../nodes/MolecularEntity.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'ORTHOLOG_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named ORTHOLOG_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ORTHOLOG_OF`
