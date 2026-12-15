---
id: "enum:GenerationMode"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D9.graphql#L95-L100"]
aliases: ["generation mode"]
capabilities: ["get"]
cardDigest: "sha256:e0c77e2f8d20b0c5e6bba06a8c81599ff9ba13c2c4fece9240e7ce149f9fd3c1"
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
