---
id: "pred:BEARS_SEAL"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#BEARS_SEAL"]
aliases: ["bears seal"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:52489bda269522f16b58474cef25434e34b0dc688f99c75da5f40748956abe04"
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
