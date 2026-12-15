---
id: "pred:HAS_CREDENTIAL"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_CREDENTIAL"]
aliases: ["has credential"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:4355d00f8bbe09f18c14b99d64ae51039ff6d56cfefae3c7dfe2433973b210fc"
---
# Predicate HAS_CREDENTIAL

| | |
| --- | --- |
| id | `pred:HAS_CREDENTIAL` |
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

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'HAS_CREDENTIAL'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named HAS_CREDENTIAL.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_CREDENTIAL`
