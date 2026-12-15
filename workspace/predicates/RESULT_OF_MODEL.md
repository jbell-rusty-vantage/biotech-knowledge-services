---
id: "pred:RESULT_OF_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RESULT_OF_MODEL"]
aliases: ["result of model"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:3576f8619eb43bc943889042ecc6a14f8c1703e81ff584340658133e9c5d03c0"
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
