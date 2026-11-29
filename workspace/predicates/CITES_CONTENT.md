---
id: "pred:CITES_CONTENT"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CITES_CONTENT"]
aliases: ["cites content"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c419e07664d20dc3d63fd484460d4668e96eb08d7c82822c780f445aa2978771"
---
# Predicate CITES_CONTENT

| | |
| --- | --- |
| id | `pred:CITES_CONTENT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D9](../modules/D9.md) |
| subject types | (none) |
| object types | [MediaWork](../nodes/MediaWork.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D9-12` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CITES_CONTENT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CITES_CONTENT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CITES_CONTENT`
