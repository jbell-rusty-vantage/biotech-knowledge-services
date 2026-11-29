---
id: "pred:NOMINATES_DIRECTOR"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#NOMINATES_DIRECTOR"]
aliases: ["nominates director"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:561c76b2e3c75ba7ceaccebc571ec401dcda7835f5eeb518e7049ee257abd6d6"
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
