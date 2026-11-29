---
id: "enum:SourceKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L404-L418"]
aliases: ["source kind"]
capabilities: ["get"]
cardDigest: "sha256:0fa0e179418d3fecfd01f3494e218e561baeef52d37f0539775ed6bc3898eaf9"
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
