---
id: "pred:ADJUDICATES_PATENT"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ADJUDICATES_PATENT"]
aliases: ["adjudicates patent"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:389a208014f6495eac9bf4d2634c5701a964fcb410dfaa26cc4c5ed44b683366"
---
# Predicate ADJUDICATES_PATENT

| | |
| --- | --- |
| id | `pred:ADJUDICATES_PATENT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | [Patent](../nodes/Patent.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'ADJUDICATES_PATENT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named ADJUDICATES_PATENT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ADJUDICATES_PATENT`
