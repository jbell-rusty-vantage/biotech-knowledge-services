---
id: "pred:REVISES_DETERMINATION_OF"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REVISES_DETERMINATION_OF"]
aliases: ["revises determination of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:75af3c40b30984b264cd0083de5fdb453531018e3c5f2a6c161cd9d74d61cc14"
---
# Predicate REVISES_DETERMINATION_OF

| | |
| --- | --- |
| id | `pred:REVISES_DETERMINATION_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'REVISES_DETERMINATION_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named REVISES_DETERMINATION_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REVISES_DETERMINATION_OF`
