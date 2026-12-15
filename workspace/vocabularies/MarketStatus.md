---
id: "enum:MarketStatus"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L224-L228"]
aliases: ["market status"]
capabilities: ["get"]
cardDigest: "sha256:f810f4984acf780a1f6ecd272bc2bf437d6ccc89e7f88cdb3a479941dff919ab"
---
# Enum MarketStatus

Licence-level market status, separate from licence status (LNHPD: 'Licence Status: Active' with 'Market status: Not Marketed').

Id `enum:MarketStatus` · module [D8](../modules/D8.md) · 3 values · used by 1 fields · raw SDL [sdl:MarketStatus](../sdl/MarketStatus.graphql)

## Values (3)

| value | description |
| --- | --- |
| `MARKETED` |  |
| `NOT_MARKETED` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LegalStatus](../nodes/LegalStatus.md).`marketStatus`
