---
id: "pred:CHARACTERIZES_INCIDENCE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CHARACTERIZES_INCIDENCE"]
aliases: ["characterizes incidence","REPORTS_ADVERSE_EVENT_RATE","reports adverse event rate"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:1e1ef0e9c15374c059dc89ed3685314229088fcaa2ddf2dcad283d5167f9601b"
---
# Predicate CHARACTERIZES_INCIDENCE

| | |
| --- | --- |
| id | `pred:CHARACTERIZES_INCIDENCE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | [REPORTS_ADVERSE_EVENT_RATE](REPORTS_ADVERSE_EVENT_RATE.md) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CHARACTERIZES_INCIDENCE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CHARACTERIZES_INCIDENCE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CHARACTERIZES_INCIDENCE`
