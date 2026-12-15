---
id: "pred:IMPLEMENTS_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#IMPLEMENTS_MODEL"]
aliases: ["implements model"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:eda337bcdba84d632aceb191c3dee878e81533f14fdd6b94e65638085c24d8d3"
---
# Predicate IMPLEMENTS_MODEL

| | |
| --- | --- |
| id | `pred:IMPLEMENTS_MODEL` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md), [Device](../nodes/Device.md) |
| object types | [ModelVersion](../nodes/ModelVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D14-11` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'IMPLEMENTS_MODEL'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named IMPLEMENTS_MODEL.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#IMPLEMENTS_MODEL`
