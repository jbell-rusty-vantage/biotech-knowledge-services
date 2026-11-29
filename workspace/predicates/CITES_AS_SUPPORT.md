---
id: "pred:CITES_AS_SUPPORT"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CITES_AS_SUPPORT"]
aliases: ["cites as support"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:bafe893c15d671a656dd55e867531ad517fc3e7563afd1194f706f59c54c684e"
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
