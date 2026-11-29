---
id: "pred:LINKS_TO_OFFER"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#LINKS_TO_OFFER"]
aliases: ["links to offer"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:ab39a9250f6ef281fae6ad32cefd7a26c6655132eccbd5945f6dd4b4866a6e43"
---
# Predicate LINKS_TO_OFFER

| | |
| --- | --- |
| id | `pred:LINKS_TO_OFFER` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D9](../modules/D9.md) |
| subject types | [MediaWork](../nodes/MediaWork.md) |
| object types | [MerchantListing](../nodes/MerchantListing.md), [Offer](../nodes/Offer.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CM-01`, `CQ-CM-04`, `Q-D9-21` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'LINKS_TO_OFFER'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named LINKS_TO_OFFER.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#LINKS_TO_OFFER`
