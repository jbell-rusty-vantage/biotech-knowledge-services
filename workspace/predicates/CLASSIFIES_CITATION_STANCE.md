---
id: "pred:CLASSIFIES_CITATION_STANCE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CLASSIFIES_CITATION_STANCE"]
aliases: ["classifies citation stance"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c1f8dacff67e0349d08ab094455578b3e0213081fd5590296b2df648235d5eaa"
---
# Predicate CLASSIFIES_CITATION_STANCE

| | |
| --- | --- |
| id | `pred:CLASSIFIES_CITATION_STANCE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CLASSIFIES_CITATION_STANCE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CLASSIFIES_CITATION_STANCE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CLASSIFIES_CITATION_STANCE`
