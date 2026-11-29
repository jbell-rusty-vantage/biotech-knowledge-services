---
id: "pred:DERIVED_FROM_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DERIVED_FROM_MODEL"]
aliases: ["derived from model"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:6697e698ea859366af7028405af5aea0f71b1343c781553a4b260e0861713f9c"
---
# Predicate DERIVED_FROM_MODEL

| | |
| --- | --- |
| id | `pred:DERIVED_FROM_MODEL` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md) |
| object types | [ModelVersion](../nodes/ModelVersion.md) |
| literal forms | (none) |
| qualifiers | `derivationKind` |
| aliases | (none) |
| questions | `Q-D14-03`, `Q-D14-12` |

## Typed edge or Assertion only

A typed edge exists: [DERIVED_FROM_MODEL](../relationships/DERIVED_FROM_MODEL.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DERIVED_FROM_MODEL'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DERIVED_FROM_MODEL`
