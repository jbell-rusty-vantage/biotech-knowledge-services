---
id: "pred:OFF_MARKET"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OFF_MARKET"]
aliases: ["off market"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:5a2f710cc2360c2b813f92ae292e8e3fcb97d397754496ae754a045e58597888"
---
# Predicate OFF_MARKET

| | |
| --- | --- |
| id | `pred:OFF_MARKET` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [LabelVersion](../nodes/LabelVersion.md), [Product](../nodes/Product.md) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D6-19` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'OFF_MARKET'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named OFF_MARKET.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OFF_MARKET`
