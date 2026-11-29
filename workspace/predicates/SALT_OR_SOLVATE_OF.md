---
id: "pred:SALT_OR_SOLVATE_OF"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#SALT_OR_SOLVATE_OF"]
aliases: ["salt or solvate of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:a9714bcb012076889f35c0ac093ea40bff2a3a5e2cdefe5f7858d0aa1cf5023e"
---
# Predicate SALT_OR_SOLVATE_OF

| | |
| --- | --- |
| id | `pred:SALT_OR_SOLVATE_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'SALT_OR_SOLVATE_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named SALT_OR_SOLVATE_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#SALT_OR_SOLVATE_OF`
