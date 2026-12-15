---
id: "pred:REPORTS_ASSOCIATION_SCORE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_ASSOCIATION_SCORE"]
aliases: ["reports association score"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:b4ca17507174785ce1fd571ed85b4abe6724889c21a9dddd76a13db7c1f9783a"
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
