---
id: "pred:OPERATIONALIZED_BY"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#OPERATIONALIZED_BY"]
aliases: ["operationalized by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:d3201daebc87f6a001ac8d4b0e15f1a27dcc02652d5b8752f6b84d9d20987019"
---
# Predicate OPERATIONALIZED_BY

| | |
| --- | --- |
| id | `pred:OPERATIONALIZED_BY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [Target](../nodes/Target.md) |
| object types | [Biomarker](../nodes/Biomarker.md), [Condition](../nodes/Condition.md), [Metric](../nodes/Metric.md), [Outcome](../nodes/Outcome.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D3-04`, `Q-D5-01`, `Q-D5-14`, `Q-D5-20` |

## Typed edge or Assertion only

A typed edge exists: [OPERATIONALIZED_BY](../relationships/OPERATIONALIZED_BY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'OPERATIONALIZED_BY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OPERATIONALIZED_BY`
