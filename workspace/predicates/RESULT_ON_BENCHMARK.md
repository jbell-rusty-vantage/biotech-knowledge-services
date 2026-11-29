---
id: "pred:RESULT_ON_BENCHMARK"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RESULT_ON_BENCHMARK"]
aliases: ["result on benchmark"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:8f1d6587134509eebe9a194b9251634e8a02a98b4555b11d2280834fa6352fcd"
---
# Predicate RESULT_ON_BENCHMARK

| | |
| --- | --- |
| id | `pred:RESULT_ON_BENCHMARK` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [EvaluationResult](../nodes/EvaluationResult.md) |
| object types | [BenchmarkVersion](../nodes/BenchmarkVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D14-04` |

## Typed edge or Assertion only

A typed edge exists: [RESULT_ON_BENCHMARK](../relationships/RESULT_ON_BENCHMARK.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'RESULT_ON_BENCHMARK'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RESULT_ON_BENCHMARK`
