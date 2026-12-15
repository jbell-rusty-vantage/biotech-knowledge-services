---
id: "pred:NUTRIENT_EXPRESSED_AS"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#NUTRIENT_EXPRESSED_AS"]
aliases: ["nutrient expressed as"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:5cc0e9230e9346ba9626712da1eea8670852c6c5e0b196781d2c121911e78f6e"
---
# Predicate NUTRIENT_EXPRESSED_AS

| | |
| --- | --- |
| id | `pred:NUTRIENT_EXPRESSED_AS` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [Constituent](../nodes/Constituent.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-02` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'NUTRIENT_EXPRESSED_AS'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named NUTRIENT_EXPRESSED_AS.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#NUTRIENT_EXPRESSED_AS`
