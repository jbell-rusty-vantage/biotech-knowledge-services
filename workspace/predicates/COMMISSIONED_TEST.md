---
id: "pred:COMMISSIONED_TEST"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#COMMISSIONED_TEST"]
aliases: ["commissioned test"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:efc6fb39c28a7465540a601cc5636ef47feb903f5cfe59689830fde1decd790f"
---
# Predicate COMMISSIONED_TEST

| | |
| --- | --- |
| id | `pred:COMMISSIONED_TEST` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [QualityResult](../nodes/QualityResult.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'COMMISSIONED_TEST'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named COMMISSIONED_TEST.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#COMMISSIONED_TEST`
