---
id: "pred:DISCLOSES_INTERESTS_OF"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DISCLOSES_INTERESTS_OF"]
aliases: ["discloses interests of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:4a7366aa7180b75d219b91c2008932bbd5c7695eebde8524859db6d5e7aea993"
---
# Predicate DISCLOSES_INTERESTS_OF

| | |
| --- | --- |
| id | `pred:DISCLOSES_INTERESTS_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | [Source](../nodes/Source.md) |
| object types | [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D7-20` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'DISCLOSES_INTERESTS_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named DISCLOSES_INTERESTS_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DISCLOSES_INTERESTS_OF`
