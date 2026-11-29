---
id: "pred:REPORTS_REPORT_COUNT"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_REPORT_COUNT"]
aliases: ["reports report count"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:d362c12ef26a8d9c049981cb385ea92adb42492ecb6cc73cbb72f866984ec856"
---
# Predicate REPORTS_REPORT_COUNT

| | |
| --- | --- |
| id | `pred:REPORTS_REPORT_COUNT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Condition](../nodes/Condition.md), [Organization](../nodes/Organization.md) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-06` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'REPORTS_REPORT_COUNT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named REPORTS_REPORT_COUNT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTS_REPORT_COUNT`
