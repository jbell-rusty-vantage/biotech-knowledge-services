---
id: "pred:RESULT_OF_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RESULT_OF_MODEL"]
aliases: ["result of model"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:fe1acf28ec2c5638d2e6a23fd00987f0830449aa9466fccb81a022d53159bf46"
---
# Predicate RESULT_OF_MODEL

| | |
| --- | --- |
| id | `pred:RESULT_OF_MODEL` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [EvaluationResult](../nodes/EvaluationResult.md) |
| object types | [ModelVersion](../nodes/ModelVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D14-04` |

## Typed edge or Assertion only

A typed edge exists: [RESULT_OF_MODEL](../relationships/RESULT_OF_MODEL.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'RESULT_OF_MODEL'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RESULT_OF_MODEL`
