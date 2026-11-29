---
id: "enum:ReferenceIntervalKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L232-L237"]
aliases: ["reference interval kind"]
capabilities: ["get"]
cardDigest: "sha256:80f535c29c28a32d186cf3889efb14d94d1299a7a684195913b8bd0cd0a703e6"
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
