---
id: "pred:ORGANIZES_BENCHMARK"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ORGANIZES_BENCHMARK"]
aliases: ["organizes benchmark"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:0020365a7aab19f70518b0048ad6594b7e225fca7bd794394fcdbc5cc09ac569"
---
# Predicate ORGANIZES_BENCHMARK

| | |
| --- | --- |
| id | `pred:ORGANIZES_BENCHMARK` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [BenchmarkVersion](../nodes/BenchmarkVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D14-04` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'ORGANIZES_BENCHMARK'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named ORGANIZES_BENCHMARK.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ORGANIZES_BENCHMARK`
