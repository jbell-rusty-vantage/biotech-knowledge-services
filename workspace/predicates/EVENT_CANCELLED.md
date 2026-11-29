---
id: "pred:EVENT_CANCELLED"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_CANCELLED"]
aliases: ["event cancelled"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:6d36f9bf349d7a272934c4b860263caa709d394d1d276daf0f7c1b03d6401e12"
---
# Predicate EVENT_CANCELLED

| | |
| --- | --- |
| id | `pred:EVENT_CANCELLED` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-TM-03`, `Q-D13-11` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_CANCELLED'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_CANCELLED.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_CANCELLED`
