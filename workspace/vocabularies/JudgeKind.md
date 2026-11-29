---
id: "enum:JudgeKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L311-L318"]
aliases: ["judge kind"]
capabilities: ["get"]
cardDigest: "sha256:22c1c3f3b38455a24e56fc13b93a744e0afd24c0220fbfdbbc9341cdba8bc351"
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
