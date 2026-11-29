---
id: "pred:REPORTS_ASSOCIATION_SCORE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_ASSOCIATION_SCORE"]
aliases: ["reports association score"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:4f8dfd99c50d864a486b04ed1a7597253edb949a1d3012af745aaf28408d2831"
---
# Predicate REPORTS_ASSOCIATION_SCORE

| | |
| --- | --- |
| id | `pred:REPORTS_ASSOCIATION_SCORE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | [MolecularEntity](../nodes/MolecularEntity.md) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-05` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'REPORTS_ASSOCIATION_SCORE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named REPORTS_ASSOCIATION_SCORE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTS_ASSOCIATION_SCORE`
