---
id: "enum:ListingKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L229-L235"]
aliases: ["listing kind"]
capabilities: ["get"]
cardDigest: "sha256:009ba522023f6c4753baf608bd13464b57d8e941e682e403bdbfc5e83ebdb190"
---
# Enum ListingKind

What kind of commerce page the listing is.

Id `enum:ListingKind` · module [D6](../modules/D6.md) · 5 values · used by 1 fields · raw SDL [sdl:ListingKind](../sdl/ListingKind.graphql)

## Values (5)

| value | description |
| --- | --- |
| `MARKETPLACE_DETAIL_PAGE` |  |
| `RETAILER_ITEM` |  |
| `DTC_PRODUCT_PAGE` |  |
| `MENU_ITEM_PAGE` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [MerchantListing](../nodes/MerchantListing.md).`listingKind`
