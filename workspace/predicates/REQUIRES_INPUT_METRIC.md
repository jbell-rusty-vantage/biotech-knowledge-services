---
id: "pred:REQUIRES_INPUT_METRIC"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REQUIRES_INPUT_METRIC"]
aliases: ["requires input metric"]
capabilities: ["get","neighbors","propose:edge.structural"]
cardDigest: "sha256:f27b7de310630bd55056d840cd87c321358c1d73954bdab5d2833794600b630f"
---
# Predicate REQUIRES_INPUT_METRIC

| | |
| --- | --- |
| id | `pred:REQUIRES_INPUT_METRIC` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md) |
| object types | [Metric](../nodes/Metric.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-DX-04`, `CQ-DX-07`, `Q-D4-26` |

## Typed edge or Assertion only

A typed edge exists: [REQUIRES_INPUT_METRIC](../relationships/REQUIRES_INPUT_METRIC.md) (structural). Each stored edge is authorized by one Assertion with `predicate: 'REQUIRES_INPUT_METRIC'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.structural`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REQUIRES_INPUT_METRIC`
