---
id: "enum:ReadoutStage"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D13.graphql#L91-L97"]
aliases: ["readout stage"]
capabilities: ["get"]
cardDigest: "sha256:8338c66c6895e4f0a96f34c62a44e6ff00112aa3fc2a5e33c6c89dd5ccf392c5"
---
# Enum ReadoutStage

Stage of a readout as the source names it (qualifier on READOUT).

Id `enum:ReadoutStage` · module [D13](../modules/D13.md) · 5 values · used by 1 fields · raw SDL [sdl:ReadoutStage](../sdl/ReadoutStage.graphql)

## Values (5)

| value | description |
| --- | --- |
| `TOPLINE` |  |
| `INTERIM` |  |
| `PRIMARY` |  |
| `FINAL` |  |
| `LONG_TERM_FOLLOW_UP` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Event](../nodes/Event.md).`readoutStage`
