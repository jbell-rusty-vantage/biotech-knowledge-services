---
id: "pred:REPORTED_COUNTERFEIT"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTED_COUNTERFEIT"]
aliases: ["reported counterfeit"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:cb91b9260178a4abf3425e3aaee8dbdb3d350e68ee5778be464494eb47c184ee"
---
# Predicate REPORTED_COUNTERFEIT

| | |
| --- | --- |
| id | `pred:REPORTED_COUNTERFEIT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D8-07` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'REPORTED_COUNTERFEIT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named REPORTED_COUNTERFEIT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTED_COUNTERFEIT`
