---
id: "pred:COVERS"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#COVERS"]
aliases: ["covers"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:40e2e1f79813c110e6fe9ac05fff8eb7d6fb651e52de5fbfef3dba351ff7aee7"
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
