---
id: "pred:BEARS_SEAL"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#BEARS_SEAL"]
aliases: ["bears seal"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:0bc98b7cf09dcb80200de853a5c46a88a4bfb4ec10aae82258ee68edf9cd1671"
---
# Predicate BEARS_SEAL

| | |
| --- | --- |
| id | `pred:BEARS_SEAL` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [LabelVersion](../nodes/LabelVersion.md) |
| object types | [CertificationListing](../nodes/CertificationListing.md), [LabelVersion](../nodes/LabelVersion.md), [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'BEARS_SEAL'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named BEARS_SEAL.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#BEARS_SEAL`
