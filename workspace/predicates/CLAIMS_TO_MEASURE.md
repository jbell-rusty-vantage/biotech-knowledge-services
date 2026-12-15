---
id: "pred:CLAIMS_TO_MEASURE"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CLAIMS_TO_MEASURE"]
aliases: ["claims to measure"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:d68698c4277c7f801882f3238a9417a3ec55e16388b7331245234edd13b9187d"
---
# Predicate CLAIMS_TO_MEASURE

| | |
| --- | --- |
| id | `pred:CLAIMS_TO_MEASURE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [Device](../nodes/Device.md), [LabTest](../nodes/LabTest.md), [Product](../nodes/Product.md) |
| object types | [Metric](../nodes/Metric.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D4-08`, `Q-D4-18` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CLAIMS_TO_MEASURE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CLAIMS_TO_MEASURE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CLAIMS_TO_MEASURE`
