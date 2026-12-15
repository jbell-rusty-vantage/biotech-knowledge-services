---
id: "pred:CHARACTERIZES_REGULATORY_RECORD"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CHARACTERIZES_REGULATORY_RECORD"]
aliases: ["characterizes regulatory record"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:bc5ae838946f7b999d9bf6443ad37a7e4cd56c6d288041586b4bc99b365a670a"
---
# Predicate CHARACTERIZES_REGULATORY_RECORD

| | |
| --- | --- |
| id | `pred:CHARACTERIZES_REGULATORY_RECORD` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | (none) |
| object types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-MF-03` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CHARACTERIZES_REGULATORY_RECORD'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CHARACTERIZES_REGULATORY_RECORD.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CHARACTERIZES_REGULATORY_RECORD`
