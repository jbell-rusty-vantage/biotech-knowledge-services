---
id: "pred:OFFERS_INTERVENTION"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFERS_INTERVENTION"]
aliases: ["offers intervention"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:6b7666720c45cceb810739d8b46d62037059717a339643018fea0c0ff3866b78"
---
# Predicate OFFERS_INTERVENTION

| | |
| --- | --- |
| id | `pred:OFFERS_INTERVENTION` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Offer](../nodes/Offer.md), [Organization](../nodes/Organization.md), [Product](../nodes/Product.md) |
| object types | [Intervention](../nodes/Intervention.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D5-17`, `Q-D7-10` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'OFFERS_INTERVENTION'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named OFFERS_INTERVENTION.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OFFERS_INTERVENTION`
