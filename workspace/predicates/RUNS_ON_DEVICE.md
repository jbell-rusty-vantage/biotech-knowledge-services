---
id: "pred:RUNS_ON_DEVICE"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RUNS_ON_DEVICE"]
aliases: ["runs on device"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:7642edccf1647644d38f247fa9a43dfa915617e589d539b4fa16f996c0f3ba9a"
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
