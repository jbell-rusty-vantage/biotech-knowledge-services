---
id: "pred:HIGHER_BIOAVAILABILITY_THAN"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HIGHER_BIOAVAILABILITY_THAN"]
aliases: ["higher bioavailability than"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:f9a011c9206078e32784c13635dc19ab9b283f9ab70b25d533408f1a3325a99c"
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
