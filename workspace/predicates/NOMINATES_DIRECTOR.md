---
id: "pred:NOMINATES_DIRECTOR"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#NOMINATES_DIRECTOR"]
aliases: ["nominates director"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:b1d1b9c3da65e1f71ad653872b98d8cacec9b4b63c9288de699344dfd6390233"
---
# Predicate NOMINATES_DIRECTOR

| | |
| --- | --- |
| id | `pred:NOMINATES_DIRECTOR` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D7-02` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'NOMINATES_DIRECTOR'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named NOMINATES_DIRECTOR.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#NOMINATES_DIRECTOR`
