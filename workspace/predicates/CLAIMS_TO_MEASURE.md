---
id: "pred:CLAIMS_TO_MEASURE"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CLAIMS_TO_MEASURE"]
aliases: ["claims to measure"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:7d0537bccd87fb85c643612776ddd698a221778fb318bc5cd33c16c03cea302c"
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
