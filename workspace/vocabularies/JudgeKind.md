---
id: "enum:JudgeKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L311-L318"]
aliases: ["judge kind"]
capabilities: ["get"]
cardDigest: "sha256:8a33fa72f50e4bae73dde8e54183a453a7e39982d855eb002c39c84be4be31ee"
---
# Enum JudgeKind

verification.v1 JudgmentSchema.judgeKind.

Id `enum:JudgeKind` · module [K](../modules/K.md) · 6 values · used by 1 fields · raw SDL [sdl:JudgeKind](../sdl/JudgeKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `DETERMINISTIC` |  |
| `NLI` |  |
| `LLM` |  |
| `HUMAN` |  |
| `POLICY` |  |
| `STATISTICAL` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Adjudication](../nodes/Adjudication.md).`judgeKind`
