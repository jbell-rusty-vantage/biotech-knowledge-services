---
id: "pred:PROCESS_ALLERGEN_NOTE"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PROCESS_ALLERGEN_NOTE"]
aliases: ["process allergen note"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:bc1b8ed6be0483c3371931d38b724bd2b3f63cc41f2672609142a933cc8f5c4f"
---
# Predicate PROCESS_ALLERGEN_NOTE

| | |
| --- | --- |
| id | `pred:PROCESS_ALLERGEN_NOTE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-27` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'PROCESS_ALLERGEN_NOTE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named PROCESS_ALLERGEN_NOTE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PROCESS_ALLERGEN_NOTE`
