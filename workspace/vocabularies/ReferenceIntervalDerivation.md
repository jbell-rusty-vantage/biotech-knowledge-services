---
id: "enum:ReferenceIntervalDerivation"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L240-L248"]
aliases: ["reference interval derivation"]
capabilities: ["get"]
cardDigest: "sha256:e77ccb95c33a8743c7b60d0698b52ee16ad93bf7eed3dbfc99b09eaa4714fa08"
---
# Enum ReferenceIntervalDerivation

Pinned ReferenceIntervalDerivation plus VENDOR_DEFINED.

Id `enum:ReferenceIntervalDerivation` · module [D4](../modules/D4.md) · 7 values · used by 1 fields · raw SDL [sdl:ReferenceIntervalDerivation](../sdl/ReferenceIntervalDerivation.graphql)

## Values (7)

| value | description |
| --- | --- |
| `ESTABLISHED` |  |
| `TRANSFERRED` |  |
| `VERIFIED` |  |
| `ADOPTED_FROM_MANUFACTURER` |  |
| `ADOPTED_FROM_GUIDELINE` |  |
| `VENDOR_DEFINED` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ReferenceIntervalVersion](../nodes/ReferenceIntervalVersion.md).`derivation`
