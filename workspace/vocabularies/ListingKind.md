---
id: "enum:ListingKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L229-L235"]
aliases: ["listing kind"]
capabilities: ["get"]
cardDigest: "sha256:70f7c58799d77097739defdaa47b217b5a3abf4f62acd1eb75b051abd7d1487c"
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
