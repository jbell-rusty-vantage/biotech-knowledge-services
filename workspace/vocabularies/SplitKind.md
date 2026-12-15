---
id: "enum:SplitKind"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L363-L372"]
aliases: ["split kind"]
capabilities: ["get"]
cardDigest: "sha256:afe08fc3525b5dfc4b5eb2ef355bf0d3198e7c7d3b6150b80ebea8ef97dcfab9"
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
