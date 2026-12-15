---
id: "pred:REPORTS_REPORT_COUNT"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_REPORT_COUNT"]
aliases: ["reports report count"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:28ccda94ff445aa9996eea2d143e379c66c787855bfa05726e129c652b4af813"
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
