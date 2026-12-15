---
id: "pred:ASSIGNS_GRADE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ASSIGNS_GRADE"]
aliases: ["assigns grade"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c31e836070a7ff517b4fbbddf96395969260e0fe549051eb0b366d604a0139b5"
---
# Predicate ASSIGNS_GRADE

| | |
| --- | --- |
| id | `pred:ASSIGNS_GRADE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-24`, `Q-D10-07` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'ASSIGNS_GRADE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named ASSIGNS_GRADE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ASSIGNS_GRADE`
