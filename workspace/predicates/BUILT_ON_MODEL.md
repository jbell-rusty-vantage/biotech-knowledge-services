---
id: "pred:BUILT_ON_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#BUILT_ON_MODEL"]
aliases: ["built on model"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:7910fe34473e6414f137c2205860b5da6c5f7e70a17f7844ba593203f56c6827"
---
# Predicate BUILT_ON_MODEL

| | |
| --- | --- |
| id | `pred:BUILT_ON_MODEL` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md) |
| object types | [ModelVersion](../nodes/ModelVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D14-10` |

## Typed edge or Assertion only

A typed edge exists: [BUILT_ON_MODEL](../relationships/BUILT_ON_MODEL.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'BUILT_ON_MODEL'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#BUILT_ON_MODEL`
