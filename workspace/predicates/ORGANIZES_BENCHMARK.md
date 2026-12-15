---
id: "pred:ORGANIZES_BENCHMARK"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ORGANIZES_BENCHMARK"]
aliases: ["organizes benchmark"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:3dd88665d81d1e41a13f97a2eb0dd49759ab091976ae5dba8f4e22c133423737"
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
