---
id: "pred:CITES_AS_SUPPORT"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CITES_AS_SUPPORT"]
aliases: ["cites as support"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:42bba052d386b9debf8c94df31f12b970924cda87738092b0f1caa744d41cdfe"
---
# Predicate CITES_AS_SUPPORT

| | |
| --- | --- |
| id | `pred:CITES_AS_SUPPORT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CITES_AS_SUPPORT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CITES_AS_SUPPORT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CITES_AS_SUPPORT`
