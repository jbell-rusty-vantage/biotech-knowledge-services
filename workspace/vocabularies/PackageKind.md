---
id: "enum:PackageKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L121-L133"]
aliases: ["package kind"]
capabilities: ["get"]
cardDigest: "sha256:a12d0712602fa6097cafc15e8139f207f8a41249a6f50cdcbf555600a0528460"
---
# Enum PackageKind

How a sellable package is composed.

Id `enum:PackageKind` · module [D6](../modules/D6.md) · 6 values · used by 1 fields · raw SDL [sdl:PackageKind](../sdl/PackageKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `CONTAINER` | One container of one variant (a bottle of 30 capsules, a 350 g pouch). |
| `MULTIPACK` | N identical containers sold as one item (two-bottle supply). |
| `KIT` | A seller-defined kit of different packages (brand SKU '-KIT'). |
| `BUNDLE` | A bundle across products or brands. |
| `SERVED_PORTION` | One served portion of a prepared food (a sandwich, a menu item); no container GTIN. |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Package](../nodes/Package.md).`packageKind`
