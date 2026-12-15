---
id: "pred:MANUFACTURES"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MANUFACTURES"]
aliases: ["manufactures","MANUFACTURES_MATERIAL","PROCESSED_INGREDIENT","manufactures material","processed ingredient"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c5ce318ad0e19e80cd3c078c90a5e9425909af8a2b493be8595d05e5ea870150"
---
# Predicate MANUFACTURES

| | |
| --- | --- |
| id | `pred:MANUFACTURES` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [IngredientMaterial](../nodes/IngredientMaterial.md), [Product](../nodes/Product.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | [MANUFACTURES_MATERIAL](MANUFACTURES_MATERIAL.md), [PROCESSED_INGREDIENT](PROCESSED_INGREDIENT.md) |
| questions | `CQ-CL-05`, `CQ-CL-08`, `CQ-MF-01`, `Q-D10-21`, `Q-D10-25`, `Q-D12-07`, `Q-D6-16`, `Q-D7-18`, `Q-D9-01`, `Q-K-15` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MANUFACTURES'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MANUFACTURES.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MANUFACTURES`
