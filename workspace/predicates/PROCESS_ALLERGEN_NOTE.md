---
id: "pred:PROCESS_ALLERGEN_NOTE"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PROCESS_ALLERGEN_NOTE"]
aliases: ["process allergen note"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:761158f726429bb6bd26a0dd4b78854950f4beaf6f5a9a662b8ff861ca76d7f7"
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
