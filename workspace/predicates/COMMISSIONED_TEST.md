---
id: "pred:COMMISSIONED_TEST"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#COMMISSIONED_TEST"]
aliases: ["commissioned test"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:16ad7284239a3347292ff5ed23dc0190dd2e5764f02706b41c5bcaba2397afcc"
---
# Predicate COMMISSIONED_TEST

| | |
| --- | --- |
| id | `pred:COMMISSIONED_TEST` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [QualityResult](../nodes/QualityResult.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'COMMISSIONED_TEST'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named COMMISSIONED_TEST.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#COMMISSIONED_TEST`
