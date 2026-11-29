---
id: "pred:MECHANISM_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MECHANISM_OF"]
aliases: ["mechanism of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:5efaf04d0286290dced5b0580d9112dd833433f046a4b80eedd2bf126ecbf65e"
---
# Predicate MECHANISM_OF

| | |
| --- | --- |
| id | `pred:MECHANISM_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [Mechanism](../nodes/Mechanism.md) |
| object types | [Condition](../nodes/Condition.md), [Outcome](../nodes/Outcome.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D2-14`, `Q-D2-26` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MECHANISM_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MECHANISM_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MECHANISM_OF`
