---
id: "pred:HAS_MIXTURE_COMPONENT"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_MIXTURE_COMPONENT"]
aliases: ["has mixture component"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:aeb01fe2ada4e763aed0a3b05db0579c0778b88d4938fd3493ccd854d4141f89"
---
# Predicate HAS_MIXTURE_COMPONENT

| | |
| --- | --- |
| id | `pred:HAS_MIXTURE_COMPONENT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| object types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'HAS_MIXTURE_COMPONENT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named HAS_MIXTURE_COMPONENT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_MIXTURE_COMPONENT`
