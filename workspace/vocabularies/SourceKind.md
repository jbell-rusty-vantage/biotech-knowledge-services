---
id: "enum:SourceKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L404-L418"]
aliases: ["source kind"]
capabilities: ["get"]
cardDigest: "sha256:2f4bcfa33e67a47120f76a80ad50a7899a139ff132918743f24b0753e386325a"
---
# Enum SourceKind

verification.v1 SourceKindSchema (capture-level kind; the editorial kind is Source.genre).

Id `enum:SourceKind` · module [K](../modules/K.md) · 13 values · used by 1 fields · raw SDL [sdl:SourceKind](../sdl/SourceKind.graphql)

## Values (13)

| value | description |
| --- | --- |
| `WEB_PAGE` |  |
| `API` |  |
| `REPOSITORY` |  |
| `PDF` |  |
| `IMAGE` |  |
| `TABLE` |  |
| `TRANSCRIPT` |  |
| `AUDIO` |  |
| `VIDEO` |  |
| `DATASET` |  |
| `REGISTRY` |  |
| `UPLOAD` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Source](../nodes/Source.md).`sourceKind`
