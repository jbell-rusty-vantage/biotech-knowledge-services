---
id: "pred:MATERIAL_PROVIDED_BY"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MATERIAL_PROVIDED_BY"]
aliases: ["material provided by"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:8d55b0bec94375cfde4245c62b9b8faf32b2db4b57754392f1ef79ce631822fd"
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
