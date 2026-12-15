---
id: "pred:CITES_AS_EVIDENCE"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CITES_AS_EVIDENCE"]
aliases: ["cites as evidence"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:1f21687ae84899b8ac6f39ea74d453aa327dca55573db36a68ff793eeda45427"
---
# Predicate CITES_AS_EVIDENCE

| | |
| --- | --- |
| id | `pred:CITES_AS_EVIDENCE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | [RegulatoryRecord](../nodes/RegulatoryRecord.md), [Study](../nodes/Study.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D8-15` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CITES_AS_EVIDENCE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CITES_AS_EVIDENCE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CITES_AS_EVIDENCE`
