---
id: "pred:CONTAINS_PACKAGE"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CONTAINS_PACKAGE"]
aliases: ["contains package"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:dc02c503ae152aab9c7e1a8cf4a20e2f5275e0304e6115ce78b37471485539bf"
---
# Predicate CONTAINS_PACKAGE

| | |
| --- | --- |
| id | `pred:CONTAINS_PACKAGE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Package](../nodes/Package.md) |
| object types | [Package](../nodes/Package.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D6-14` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CONTAINS_PACKAGE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CONTAINS_PACKAGE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CONTAINS_PACKAGE`
