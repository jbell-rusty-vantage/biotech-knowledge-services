---
id: "pred:NUTRIENT_EXPRESSED_AS"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#NUTRIENT_EXPRESSED_AS"]
aliases: ["nutrient expressed as"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:42d4c40ed32cedaae6c0bf68e73a0e0581f98a8c4de41a4b761e367f29300144"
---
# Predicate NUTRIENT_EXPRESSED_AS

| | |
| --- | --- |
| id | `pred:NUTRIENT_EXPRESSED_AS` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [Constituent](../nodes/Constituent.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-02` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'NUTRIENT_EXPRESSED_AS'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named NUTRIENT_EXPRESSED_AS.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#NUTRIENT_EXPRESSED_AS`
