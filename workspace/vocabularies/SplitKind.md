---
id: "enum:SplitKind"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L363-L372"]
aliases: ["split kind"]
capabilities: ["get"]
cardDigest: "sha256:f5c7ef239d9016fd50acc737362ef251faae6325671078020bfa3e8875c09365"
---
# Enum SplitKind

How a benchmark edition splits evaluation data from training data.

Id `enum:SplitKind` · module [D14](../modules/D14.md) · 8 values · used by 1 fields · raw SDL [sdl:SplitKind](../sdl/SplitKind.graphql)

## Values (8)

| value | description |
| --- | --- |
| `RANDOM` |  |
| `TIME` |  |
| `SEQUENCE_IDENTITY` |  |
| `SCAFFOLD` |  |
| `SIMILARITY_BINNED` |  |
| `HELD_OUT_PRIVATE` |  |
| `PROSPECTIVE` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [BenchmarkVersion](../nodes/BenchmarkVersion.md).`splitKind`
