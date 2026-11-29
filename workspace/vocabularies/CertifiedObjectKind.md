---
id: "enum:CertifiedObjectKind"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L299-L306"]
aliases: ["certified object kind"]
capabilities: ["get"]
cardDigest: "sha256:225625f540e1377ca0abdc6cec388fb9c95bf9e98d6fa4fc03ebc85ceb9c5ee4"
---
# Enum CertifiedObjectKind

What a listing says it certifies (pinned CertifiedObjectKind plus PRODUCT_ALL_SIZES).

Id `enum:CertifiedObjectKind` · module [D8](../modules/D8.md) · 6 values · used by 1 fields · raw SDL [sdl:CertifiedObjectKind](../sdl/CertifiedObjectKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `FACILITY` |  |
| `PRODUCT` |  |
| `PRODUCT_ALL_SIZES` |  |
| `LOT` |  |
| `INGREDIENT_MATERIAL` |  |
| `LABORATORY` |  |

Any value not listed here is not allowed in this release.

## Used by

- [CertificationListing](../nodes/CertificationListing.md).`coverageKind`
