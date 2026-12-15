---
id: "enum:ReadoutStage"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D13.graphql#L91-L97"]
aliases: ["readout stage"]
capabilities: ["get"]
cardDigest: "sha256:488a988b9a1230eee449c24960b225c8093f401700e78c3720b50266487e92a2"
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
