---
id: "pred:RESULT_ON_BENCHMARK"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RESULT_ON_BENCHMARK"]
aliases: ["result on benchmark"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:9e54af4a8706882db6c9d51a8ee2fe9b53447c191b218b9b711e46ee5bdfe456"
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
