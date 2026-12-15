---
id: "pred:MARKED_WITH_PATENT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MARKED_WITH_PATENT"]
aliases: ["marked with patent"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:1843c7b67597dbf88f581592056f0e2626f3d407c8ed14ca07e3e44760ef9bba"
---
# Predicate MARKED_WITH_PATENT

| | |
| --- | --- |
| id | `pred:MARKED_WITH_PATENT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Product](../nodes/Product.md) |
| object types | [Patent](../nodes/Patent.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D8-14` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MARKED_WITH_PATENT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MARKED_WITH_PATENT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MARKED_WITH_PATENT`
