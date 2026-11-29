---
id: "rel:RESULT_ON_BENCHMARK"
kind: "relationship"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:registers/relationship-register.yaml#RESULT_ON_BENCHMARK","release:rules/temporal-rules.yaml#RESULT_ON_BENCHMARK","release:sdl/modules/D14.graphql#L199-L231 (EvaluationResult)"]
aliases: ["result on benchmark"]
capabilities: ["get","neighbors","slice","find","propose:edge.assert"]
cardDigest: "sha256:c61256326a9374eb4c71f686451c66c9d47233520534221bad2b02febe3f8dc8"
---
# Relationship RESULT_ON_BENCHMARK



| | |
| --- | --- |
| id | `rel:RESULT_ON_BENCHMARK` |
| class | **asserted** — One Assertion per episode (assertionKind RELATIONSHIP, predicate = the edge type, ASSERTED_BY, HAS_SUBJECT, HAS_OBJECT). The edge carries relationshipUid, assertionUid and recordedFrom; episode types (AssertedEdgeProperties and module episode profiles) also carry the validity copied from the Assertion. At least one HAS_EVIDENCE {role: SUPPORTS} to a SourceLocator. Exclusive types reject an overlapping episode of the same asserter only. |
| module | [D14](../modules/D14.md) |
| stored direction | [EvaluationResult](../nodes/EvaluationResult.md) → [BenchmarkVersion](../nodes/BenchmarkVersion.md) (always from → to) |
| edge properties | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) |
| cardinality | exactly_one |
| temporal | **recorded-only** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_RESULT_ON_BENCHMARK_assertion`, `rel_RESULT_ON_BENCHMARK_uid`, `rel_RESULT_ON_BENCHMARK_writer` |
| write with | `edge.assert` |

## Stored direction and GraphQL fields

- Stored: `(:EvaluationResult)-[:RESULT_ON_BENCHMARK]->(:BenchmarkVersion)`.
- Fields in the stored direction (OUT): `EvaluationResult.benchmark (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (1 declared, 1 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:RESULT_ON_BENCHMARK --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [EvaluationResult](../nodes/EvaluationResult.md) | [BenchmarkVersion](../nodes/BenchmarkVersion.md) | 1 |

## Authorization and evidence

- Each stored edge is authorized by exactly one Assertion (`r.assertionUid`) with predicate [RESULT_ON_BENCHMARK](../predicates/RESULT_ON_BENCHMARK.md) (authorizing); the Assertion cites its evidence: `(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.

## Temporal rule

- recorded-only: edge carries recorded time only (recordedFrom/recordedTo); valid time, when needed, is read from the authorizing Assertion via r.assertionUid
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `Q-D14-04`
(none)

## Forbidden implications

(none)

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:registers/relationship-register.yaml#RESULT_ON_BENCHMARK`
- `release:rules/temporal-rules.yaml#RESULT_ON_BENCHMARK`
- `release:sdl/modules/D14.graphql#L199-L231 (EvaluationResult)`
