---
id: "enum:PackageKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L121-L133"]
aliases: ["package kind"]
capabilities: ["get"]
cardDigest: "sha256:3468c277262aa8521e60a5045604dd6a17dc6b1f4975ba87ce0909e9bc821424"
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
