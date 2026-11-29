---
id: "pred:DISTRIBUTES"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DISTRIBUTES"]
aliases: ["distributes","OFFERS_FOR_SALE","offers for sale"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:a3a4416e71b5e2b525f4d0c8e5b4874ca3d28f6b2d4c36911598c57bd42f24bf"
---
# Predicate DISTRIBUTES

| | |
| --- | --- |
| id | `pred:DISTRIBUTES` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [Product](../nodes/Product.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | [OFFERS_FOR_SALE](OFFERS_FOR_SALE.md) |
| questions | `CQ-CL-05`, `CQ-CL-08`, `CQ-MF-01`, `Q-D10-21`, `Q-D9-01`, `Q-K-15` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'DISTRIBUTES'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named DISTRIBUTES.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DISTRIBUTES`
