---
id: "pred:HAS_CREDENTIAL"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_CREDENTIAL"]
aliases: ["has credential"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:26051c66ceca71ae3b6906b409be09b267254f229e6c1917c09631bc417880d0"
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
