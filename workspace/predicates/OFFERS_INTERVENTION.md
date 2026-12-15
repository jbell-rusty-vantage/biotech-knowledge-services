---
id: "pred:OFFERS_INTERVENTION"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFERS_INTERVENTION"]
aliases: ["offers intervention"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:9b7898ad3c7c2b389c4ac349761b6cc32a733af480a494c8ed49c625cc6607d6"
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
