---
id: "enum:PurchaseMode"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L238-L245"]
aliases: ["purchase mode"]
capabilities: ["get"]
cardDigest: "sha256:3ce6326f089bb6c60af9f63167794a355de5d80a77354c8b09a5bcfaedf9becf"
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
