---
id: "pred:SALT_OR_SOLVATE_OF"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#SALT_OR_SOLVATE_OF"]
aliases: ["salt or solvate of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:122006da2c0e08859565c3b50bd044adc488d2248de986d744ae4b542477a1d5"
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
