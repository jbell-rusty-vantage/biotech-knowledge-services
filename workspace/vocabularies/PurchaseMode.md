---
id: "enum:PurchaseMode"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L238-L245"]
aliases: ["purchase mode"]
capabilities: ["get"]
cardDigest: "sha256:419dfaa7ce41ca04b7dfc7fe0855378d2b2d3463656ba14437d5c06d219063f6"
---
# Enum PurchaseMode

How the offer is bought (absorbs the pinned SubscriptionPlan node and OfferKind PURCHASE/SUBSCRIPTION_ONLY).

Id `enum:PurchaseMode` · module [D6](../modules/D6.md) · 6 values · used by 1 fields · raw SDL [sdl:PurchaseMode](../sdl/PurchaseMode.graphql)

## Values (6)

| value | description |
| --- | --- |
| `ONE_TIME` |  |
| `SUBSCRIPTION` |  |
| `ONE_TIME_OR_SUBSCRIPTION` |  |
| `PREORDER` |  |
| `SERVICE_BOOKING` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Offer](../nodes/Offer.md).`purchaseMode`
