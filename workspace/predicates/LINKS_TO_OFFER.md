---
id: "pred:LINKS_TO_OFFER"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#LINKS_TO_OFFER"]
aliases: ["links to offer"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:e64c2da0ec5e9fd6ea013d1792974e4daa1faf57082795515c75c1da20a741c0"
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
