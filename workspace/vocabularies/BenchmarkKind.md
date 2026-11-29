---
id: "enum:BenchmarkKind"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L354-L360"]
aliases: ["benchmark kind"]
capabilities: ["get"]
cardDigest: "sha256:419fc1b04f3115f42c117c3ecbf48f9b230282771057c1c5ee0c8457c64b3660"
---
# Enum BenchmarkKind

Kind of benchmark edition.

Id `enum:BenchmarkKind` · module [D14](../modules/D14.md) · 4 values · used by 1 fields · raw SDL [sdl:BenchmarkKind](../sdl/BenchmarkKind.graphql)

## Values (4)

| value | description |
| --- | --- |
| `STATIC_BENCHMARK` |  |
| `CHALLENGE_EDITION` |  |
| `LEADERBOARD_SNAPSHOT` |  |
| `PROSPECTIVE_VALIDATION` | Prospective wet-lab or clinical validation set defined in advance. |

Any value not listed here is not allowed in this release.

## Used by

- [BenchmarkVersion](../nodes/BenchmarkVersion.md).`benchmarkKind`
