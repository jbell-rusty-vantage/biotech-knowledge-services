---
id: "pred:HAS_MIXTURE_COMPONENT"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_MIXTURE_COMPONENT"]
aliases: ["has mixture component"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:90147554ddf313e18c254cf2a3281f3f4737f15be5396d42a13f4c0a090ede16"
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
