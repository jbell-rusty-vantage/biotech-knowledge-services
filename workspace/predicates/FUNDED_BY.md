---
id: "pred:FUNDED_BY"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#FUNDED_BY"]
aliases: ["funded by","FUNDER_ROLE_STATEMENT","funder role statement"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:e8686a7a22d48f1faaa9312badc077d56b0440abfa3040e36853be46977605b5"
---
# Predicate FUNDED_BY

| | |
| --- | --- |
| id | `pred:FUNDED_BY` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Publication](../nodes/Publication.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | `roleText` |
| aliases | [FUNDER_ROLE_STATEMENT](FUNDER_ROLE_STATEMENT.md) |
| questions | `Q-D11-08`, `Q-D3-08` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'FUNDED_BY'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named FUNDED_BY.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FUNDED_BY`
