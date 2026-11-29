---
id: "pred:CHARACTERIZES_REGULATORY_RECORD"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CHARACTERIZES_REGULATORY_RECORD"]
aliases: ["characterizes regulatory record"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c597950813e60cde0cbc24ef699e05b49aae4cc500de6e49129aa5d0a600c945"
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
