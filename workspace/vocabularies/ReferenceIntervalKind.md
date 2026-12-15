---
id: "enum:ReferenceIntervalKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L232-L237"]
aliases: ["reference interval kind"]
capabilities: ["get"]
cardDigest: "sha256:67fbd42077ca7f127444c984037bee9a01ad69be643185167414781e114d7cf7"
---
# Enum ReferenceIntervalKind

Pinned ReferenceIntervalKind plus VENDOR_TARGET (a seller-defined 'optimal' band).

Id `enum:ReferenceIntervalKind` · module [D4](../modules/D4.md) · 4 values · used by 1 fields · raw SDL [sdl:ReferenceIntervalKind](../sdl/ReferenceIntervalKind.graphql)

## Values (4)

| value | description |
| --- | --- |
| `REFERENCE_INTERVAL` |  |
| `DECISION_LIMIT` |  |
| `GUIDELINE_TARGET` |  |
| `VENDOR_TARGET` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ReferenceIntervalVersion](../nodes/ReferenceIntervalVersion.md).`intervalKind`
