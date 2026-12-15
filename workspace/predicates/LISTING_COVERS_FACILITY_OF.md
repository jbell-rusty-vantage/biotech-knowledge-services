---
id: "pred:LISTING_COVERS_FACILITY_OF"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#LISTING_COVERS_FACILITY_OF"]
aliases: ["listing covers facility of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:46f0e09d7db8a97ca9407f9abe045542436ef8f05c5af9aa37c7fe1f3d4d2614"
---
# Predicate LISTING_COVERS_FACILITY_OF

| | |
| --- | --- |
| id | `pred:LISTING_COVERS_FACILITY_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-MF-06` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'LISTING_COVERS_FACILITY_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named LISTING_COVERS_FACILITY_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#LISTING_COVERS_FACILITY_OF`
