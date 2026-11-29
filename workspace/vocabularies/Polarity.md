---
id: "enum:Polarity"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L242-L247"]
aliases: ["polarity"]
capabilities: ["get"]
cardDigest: "sha256:f52b5f316e1155455afa63261ee0bb52ceee680b1bd26379a8e65c94ceb184c1"
---
# Enum Polarity

Affirms, denies, mixed or unknown; 'not reported' is never NEGATIVE.

Id `enum:Polarity` · module [K](../modules/K.md) · 4 values · used by 1 fields · raw SDL [sdl:Polarity](../sdl/Polarity.graphql)

## Values (4)

| value | description |
| --- | --- |
| `POSITIVE` |  |
| `NEGATIVE` |  |
| `MIXED` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assertion](../nodes/Assertion.md).`polarity`
