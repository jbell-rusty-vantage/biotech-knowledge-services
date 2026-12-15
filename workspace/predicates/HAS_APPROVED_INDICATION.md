---
id: "pred:HAS_APPROVED_INDICATION"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_APPROVED_INDICATION"]
aliases: ["has approved indication","INDICATED_FOR","indicated for"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:3cd62e5d0bc092d541ef2af5e38a54ce0c7e7c356247af4a391b2abf64a429ed"
---
# Predicate HAS_APPROVED_INDICATION

| | |
| --- | --- |
| id | `pred:HAS_APPROVED_INDICATION` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Product](../nodes/Product.md) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | [INDICATED_FOR](INDICATED_FOR.md) |
| questions | `Q-D5-16` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'HAS_APPROVED_INDICATION'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named HAS_APPROVED_INDICATION.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_APPROVED_INDICATION`
