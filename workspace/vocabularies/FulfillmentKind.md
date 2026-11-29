---
id: "enum:FulfillmentKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L248-L254"]
aliases: ["fulfillment kind"]
capabilities: ["get"]
cardDigest: "sha256:ef98b8f3c031dabee8efb69d152d9b6d5a4deee9edf23ec1586283b2522b20f5"
---
# Enum FulfillmentKind

Who ships the offer, as displayed (replaces the pinned FULFILLS_OFFER edge).

Id `enum:FulfillmentKind` · module [D6](../modules/D6.md) · 5 values · used by 1 fields · raw SDL [sdl:FulfillmentKind](../sdl/FulfillmentKind.graphql)

## Values (5)

| value | description |
| --- | --- |
| `SELLER` |  |
| `HOST` |  |
| `THIRD_PARTY` |  |
| `IN_STORE` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Offer](../nodes/Offer.md).`fulfillmentKind`
