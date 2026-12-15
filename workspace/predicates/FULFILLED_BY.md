---
id: "pred:FULFILLED_BY"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#FULFILLED_BY"]
aliases: ["fulfilled by"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:f4be85922e99be3befb7118ab09458272fad69b111b7848737e115b1a22c5331"
---
# Predicate FULFILLED_BY

| | |
| --- | --- |
| id | `pred:FULFILLED_BY` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Offer](../nodes/Offer.md) |
| object types | [Offer](../nodes/Offer.md), [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'FULFILLED_BY'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named FULFILLED_BY.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FULFILLED_BY`
