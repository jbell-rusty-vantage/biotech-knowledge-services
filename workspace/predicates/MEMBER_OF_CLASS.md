---
id: "pred:MEMBER_OF_CLASS"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MEMBER_OF_CLASS"]
aliases: ["member of class"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:36ff4ba5b32a1f340c5261f138f0bf55c394ec43baa06cc3e7528ce0afab624e"
---
# Predicate MEMBER_OF_CLASS

| | |
| --- | --- |
| id | `pred:MEMBER_OF_CLASS` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | [Constituent](../nodes/Constituent.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MEMBER_OF_CLASS'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MEMBER_OF_CLASS.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MEMBER_OF_CLASS`
