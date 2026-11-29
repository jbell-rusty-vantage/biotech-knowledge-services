---
id: "pred:BRANDED_AS"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#BRANDED_AS"]
aliases: ["branded as"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:d59e3abe3c4d9f3a4dd6a04a0533c6d4831a97f11274cea929f19dc82f01905d"
---
# Predicate BRANDED_AS

| | |
| --- | --- |
| id | `pred:BRANDED_AS` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Product](../nodes/Product.md) |
| object types | [Brand](../nodes/Brand.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CM-04`, `CQ-RC-06`, `Q-D5-01`, `Q-D5-04`, `Q-D5-06`, `Q-D5-08`, `Q-D5-13`, `Q-D5-14`, `Q-D5-20`, `Q-D5-22`, `Q-D5-23`, `Q-D6-06`, `Q-D6-11`, `Q-D6-12`, `Q-D6-16`, `Q-D6-20`, `Q-D9-02` |

## Typed edge or Assertion only

A typed edge exists: [BRANDED_AS](../relationships/BRANDED_AS.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'BRANDED_AS'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#BRANDED_AS`
