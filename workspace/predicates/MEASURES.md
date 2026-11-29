---
id: "pred:MEASURES"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURES"]
aliases: ["measures"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:781ea18189d191fd54b49901e05c788ad67ad19c33d9a135eedcbd54c172fab8"
---
# Predicate MEASURES

| | |
| --- | --- |
| id | `pred:MEASURES` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [OutcomeDefinition](../nodes/OutcomeDefinition.md) |
| object types | [Biomarker](../nodes/Biomarker.md), [Condition](../nodes/Condition.md), [Metric](../nodes/Metric.md), [Outcome](../nodes/Outcome.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-03`, `CQ-ST-06`, `Q-D3-04`, `Q-D3-05` |

## Typed edge or Assertion only

A typed edge exists: [MEASURES](../relationships/MEASURES.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'MEASURES'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MEASURES`
