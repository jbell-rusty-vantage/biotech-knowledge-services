---
id: "enum:CertifiedObjectKind"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L299-L306"]
aliases: ["certified object kind"]
capabilities: ["get"]
cardDigest: "sha256:41de8f1fc495e09f5886d0350c93c50106fde107a41d35784d0fedf4258cb024"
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
