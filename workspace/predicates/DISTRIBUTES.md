---
id: "pred:DISTRIBUTES"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DISTRIBUTES"]
aliases: ["distributes","OFFERS_FOR_SALE","offers for sale"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:add2a07deadceeb3e39b1960412e590c961a25734474dfe17ce0e257d21dfe21"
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
