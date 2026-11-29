---
id: "enum:GenerationMode"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D9.graphql#L95-L100"]
aliases: ["generation mode"]
capabilities: ["get"]
cardDigest: "sha256:740e924cd3e32c86ade937ac6e8f5f933ed9ed776ff0e3694f5248750063075c"
---
# Enum GenerationMode

How an image or text was produced, as stated by the source (Q-D9-17); never a quality judgment.

Id `enum:GenerationMode` · module [D9](../modules/D9.md) · 4 values · used by 1 fields · raw SDL [sdl:GenerationMode](../sdl/GenerationMode.graphql)

## Values (4)

| value | description |
| --- | --- |
| `AUTHORED_OR_CAPTURED` |  |
| `AI_GENERATED` |  |
| `AI_ASSISTED` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [MediaWork](../nodes/MediaWork.md).`generationMode`
