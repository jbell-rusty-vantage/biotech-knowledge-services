---
id: "pred:HIGHER_BIOAVAILABILITY_THAN"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HIGHER_BIOAVAILABILITY_THAN"]
aliases: ["higher bioavailability than"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:714ffc40055d6aa251d1b410d7a564e5735237c011053266536b4bd36efac0be"
---
# Predicate HIGHER_BIOAVAILABILITY_THAN

| | |
| --- | --- |
| id | `pred:HIGHER_BIOAVAILABILITY_THAN` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| object types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-11` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'HIGHER_BIOAVAILABILITY_THAN'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named HIGHER_BIOAVAILABILITY_THAN.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HIGHER_BIOAVAILABILITY_THAN`
