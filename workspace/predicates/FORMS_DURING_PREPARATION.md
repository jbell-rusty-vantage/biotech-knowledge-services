---
id: "pred:FORMS_DURING_PREPARATION"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#FORMS_DURING_PREPARATION"]
aliases: ["forms during preparation"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:6cc1b3cdb1995435a6f0fad93cf298941e37925dc1faca76a2df2f13876bd986"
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
