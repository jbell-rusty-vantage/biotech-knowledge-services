---
id: "pred:FORECASTS"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#FORECASTS"]
aliases: ["forecasts"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:b49e816f8bc0d5929b50f12e5039ba78577c5853e048483cc937956b1ae89842"
---
# Predicate FORECASTS

| | |
| --- | --- |
| id | `pred:FORECASTS` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | (none) |
| object types | [Event](../nodes/Event.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-20` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'FORECASTS'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named FORECASTS.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FORECASTS`
