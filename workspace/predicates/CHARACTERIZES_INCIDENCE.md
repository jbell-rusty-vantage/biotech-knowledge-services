---
id: "pred:CHARACTERIZES_INCIDENCE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CHARACTERIZES_INCIDENCE"]
aliases: ["characterizes incidence","REPORTS_ADVERSE_EVENT_RATE","reports adverse event rate"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:077a8acf88463527f6baefb00f8e411c4bfc676696133bd8964b25df83b9e1d8"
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
