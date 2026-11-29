---
id: "pred:EVENT_EFFECTIVE"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_EFFECTIVE"]
aliases: ["event effective"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:0426bd87c6f6b1858022d2c2804b460eaa3714201e8069470f16ca896869db0e"
---
# Predicate EVENT_EFFECTIVE

| | |
| --- | --- |
| id | `pred:EVENT_EFFECTIVE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-TM-03` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_EFFECTIVE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_EFFECTIVE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_EFFECTIVE`
