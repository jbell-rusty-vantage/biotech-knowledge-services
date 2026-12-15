---
id: "enum:FulfillmentKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L248-L254"]
aliases: ["fulfillment kind"]
capabilities: ["get"]
cardDigest: "sha256:946c390a877eb24a114337d45d6ba11487d1b9788dc61b27b7107573156e3e87"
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
