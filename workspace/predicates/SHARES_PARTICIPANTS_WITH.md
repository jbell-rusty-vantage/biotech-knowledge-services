---
id: "pred:SHARES_PARTICIPANTS_WITH"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#SHARES_PARTICIPANTS_WITH"]
aliases: ["shares participants with"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:2c67cf940292290a20d588cd0e7916d23a687c9edbe4dece670da736e34a2b11"
---
# Predicate SHARES_PARTICIPANTS_WITH

| | |
| --- | --- |
| id | `pred:SHARES_PARTICIPANTS_WITH` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Study](../nodes/Study.md) |
| object types | [Study](../nodes/Study.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-07` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'SHARES_PARTICIPANTS_WITH'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named SHARES_PARTICIPANTS_WITH.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#SHARES_PARTICIPANTS_WITH`
