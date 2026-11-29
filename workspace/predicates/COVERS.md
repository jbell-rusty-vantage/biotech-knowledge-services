---
id: "pred:COVERS"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#COVERS"]
aliases: ["covers"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:1c6b146a61d5bc3fa3b13d766b80b6b291b40fc0f01fb3bef4095659d2729eed"
---
# Predicate COVERS

| | |
| --- | --- |
| id | `pred:COVERS` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [CertificationListing](../nodes/CertificationListing.md) |
| object types | [Lot](../nodes/Lot.md), [Product](../nodes/Product.md), [ProductVariant](../nodes/ProductVariant.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-PF-03a`, `Q-D8-08`, `Q-D8-19` |

## Typed edge or Assertion only

A typed edge exists: [COVERS](../relationships/COVERS.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'COVERS'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#COVERS`
