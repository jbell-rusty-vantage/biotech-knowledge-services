---
id: "pred:FORMS_DURING_PREPARATION"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#FORMS_DURING_PREPARATION"]
aliases: ["forms during preparation"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:449893989ebb21a148d4cbc32bf4d07a8c52a2acc8466aad500ebc6007716013"
---
# Predicate FORMS_DURING_PREPARATION

| | |
| --- | --- |
| id | `pred:FORMS_DURING_PREPARATION` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | [FoodCategory](../nodes/FoodCategory.md), [FoodItem](../nodes/FoodItem.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-03` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'FORMS_DURING_PREPARATION'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named FORMS_DURING_PREPARATION.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FORMS_DURING_PREPARATION`
