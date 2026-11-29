---
id: "pred:CLASSIFIES_CITATION_STANCE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CLASSIFIES_CITATION_STANCE"]
aliases: ["classifies citation stance"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:63432a415f28505ec1a56fad9ac6c29d63539ac869b98264d3acd1c3b81e5cf7"
---
# Predicate CLASSIFIES_CITATION_STANCE

| | |
| --- | --- |
| id | `pred:CLASSIFIES_CITATION_STANCE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CLASSIFIES_CITATION_STANCE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CLASSIFIES_CITATION_STANCE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CLASSIFIES_CITATION_STANCE`
