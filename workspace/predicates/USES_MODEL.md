---
id: "pred:USES_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#USES_MODEL"]
aliases: ["uses model"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:0f5e317a85dfdf56088887fb1bea31ce3ef68794927ad8175451ef4d02479e71"
---
# Predicate USES_MODEL

| | |
| --- | --- |
| id | `pred:USES_MODEL` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [ModelVersion](../nodes/ModelVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D14-06` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'USES_MODEL'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named USES_MODEL.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#USES_MODEL`
