---
id: "pred:ORTHOLOG_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ORTHOLOG_OF"]
aliases: ["ortholog of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:4b5d69b36e13c42d06e3e0413fcec21db57bd49ef1244a6e1e4c4f7384bfd4f0"
---
# Predicate ORTHOLOG_OF

| | |
| --- | --- |
| id | `pred:ORTHOLOG_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [MolecularEntity](../nodes/MolecularEntity.md) |
| object types | [MolecularEntity](../nodes/MolecularEntity.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'ORTHOLOG_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named ORTHOLOG_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ORTHOLOG_OF`
