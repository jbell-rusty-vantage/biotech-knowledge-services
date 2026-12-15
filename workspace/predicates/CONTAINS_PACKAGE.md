---
id: "pred:CONTAINS_PACKAGE"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CONTAINS_PACKAGE"]
aliases: ["contains package"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:4adb02d7626ba0b03cfd0038188681c726ede6208379db1b0ae72e32f6789fbc"
---
# Predicate CONTAINS_PACKAGE

| | |
| --- | --- |
| id | `pred:CONTAINS_PACKAGE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Package](../nodes/Package.md) |
| object types | [Package](../nodes/Package.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D6-14` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CONTAINS_PACKAGE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CONTAINS_PACKAGE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CONTAINS_PACKAGE`
