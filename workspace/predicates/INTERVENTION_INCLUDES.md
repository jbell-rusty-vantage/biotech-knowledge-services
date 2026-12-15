---
id: "pred:INTERVENTION_INCLUDES"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INTERVENTION_INCLUDES"]
aliases: ["intervention includes"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:05741167b15e92647a901646e1ed57a19af847b0dc3d0a2f3dac4c2ee56fd492"
---
# Predicate INTERVENTION_INCLUDES

| | |
| --- | --- |
| id | `pred:INTERVENTION_INCLUDES` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [Intervention](../nodes/Intervention.md) |
| object types | [Intervention](../nodes/Intervention.md) |
| literal forms | (none) |
| qualifiers | `dose`, `role` |
| aliases | (none) |
| questions | `Q-D5-25`, `Q-D5-28` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'INTERVENTION_INCLUDES'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named INTERVENTION_INCLUDES.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INTERVENTION_INCLUDES`
