---
id: "pred:REPORTS_DISPROPORTIONALITY_SIGNAL"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_DISPROPORTIONALITY_SIGNAL"]
aliases: ["reports disproportionality signal"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:b760d675c5348c8c8c0d5db10719285d47c668d2801d3c28036ac2f2d8307e6b"
---
# Predicate REPORTS_DISPROPORTIONALITY_SIGNAL

| | |
| --- | --- |
| id | `pred:REPORTS_DISPROPORTIONALITY_SIGNAL` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-06` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'REPORTS_DISPROPORTIONALITY_SIGNAL'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named REPORTS_DISPROPORTIONALITY_SIGNAL.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTS_DISPROPORTIONALITY_SIGNAL`
