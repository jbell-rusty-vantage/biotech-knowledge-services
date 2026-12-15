---
id: "pred:MATERIAL_PROVIDED_BY"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MATERIAL_PROVIDED_BY"]
aliases: ["material provided by"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:f79fda86c7fc9bef4c602d558d6be738b833b222864c37f28d8812e803503627"
---
# Predicate MATERIAL_PROVIDED_BY

| | |
| --- | --- |
| id | `pred:MATERIAL_PROVIDED_BY` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [InterventionComponent](../nodes/InterventionComponent.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-01`, `Q-D3-08` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MATERIAL_PROVIDED_BY'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MATERIAL_PROVIDED_BY.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MATERIAL_PROVIDED_BY`
