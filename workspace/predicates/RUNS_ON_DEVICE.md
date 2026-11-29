---
id: "pred:RUNS_ON_DEVICE"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RUNS_ON_DEVICE"]
aliases: ["runs on device"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:3d7000cfc011a3e59dc0109c9312f7cdab1682c2d7774e32119099b5e4dca95c"
---
# Predicate RUNS_ON_DEVICE

| | |
| --- | --- |
| id | `pred:RUNS_ON_DEVICE` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md) |
| object types | [Device](../nodes/Device.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-DX-09`, `Q-D4-07`, `Q-D4-09`, `Q-D4-17`, `Q-D4-23` |

## Typed edge or Assertion only

A typed edge exists: [RUNS_ON_DEVICE](../relationships/RUNS_ON_DEVICE.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'RUNS_ON_DEVICE'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RUNS_ON_DEVICE`
