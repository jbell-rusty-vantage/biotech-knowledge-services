---
id: "pred:CONTRACT_MANUFACTURES_FOR"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CONTRACT_MANUFACTURES_FOR"]
aliases: ["contract manufactures for"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:03114410d8ef36489ff4c0b94423f6033d1adfa97688a11aa8db284abc51421c"
---
# Predicate CONTRACT_MANUFACTURES_FOR

| | |
| --- | --- |
| id | `pred:CONTRACT_MANUFACTURES_FOR` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | `product` |
| aliases | (none) |
| questions | `CQ-CL-05`, `CQ-CL-08`, `CQ-MF-01`, `Q-D10-21`, `Q-D7-18`, `Q-D9-01`, `Q-K-15` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CONTRACT_MANUFACTURES_FOR'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CONTRACT_MANUFACTURES_FOR.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CONTRACT_MANUFACTURES_FOR`
