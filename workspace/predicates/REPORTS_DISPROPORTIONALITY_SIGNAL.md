---
id: "pred:REPORTS_DISPROPORTIONALITY_SIGNAL"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_DISPROPORTIONALITY_SIGNAL"]
aliases: ["reports disproportionality signal"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c91726b015330c634b4448868f85b3d88cebcbe9aa9c39035c8b522001bf8d32"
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
