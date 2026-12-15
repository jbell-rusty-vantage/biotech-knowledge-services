---
id: "enum:BenchmarkKind"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L354-L360"]
aliases: ["benchmark kind"]
capabilities: ["get"]
cardDigest: "sha256:7bf082caa8003f62a602da16158ceef50df7828fa89022df96b6036ce13cd93e"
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
