---
id: "enum:Polarity"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L242-L247"]
aliases: ["polarity"]
capabilities: ["get"]
cardDigest: "sha256:7b20ae26b1366ca81e072d015f9c9ee23b61318b799cdab8296b101eb4daa3ea"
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
