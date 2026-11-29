---
id: "enum:AmountReferent"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L193-L200"]
aliases: ["amount referent"]
capabilities: ["get"]
cardDigest: "sha256:2526248f64939140d151086fcab1db7e23c73248aeb47d875610c034e95b837a"
---
# Enum AmountReferent

What entity the declared amount refers to (CQ-PF-01). The salt-vs-moiety mass basis is a separate dimension, ComponentLineProperties.massBasis (D1 MassBasis; adversarial-review stage, answers D1 OQ-D1-24).

Id `enum:AmountReferent` · module [D6](../modules/D6.md) · 6 values · used by 1 fields · raw SDL [sdl:AmountReferent](../sdl/AmountReferent.graphql)

## Values (6)

| value | description |
| --- | --- |
| `AS_NAMED` |  |
| `AS_NUTRIENT` |  |
| `AS_EXTRACT_MASS` |  |
| `AS_MARKER_CONSTITUENT` |  |
| `BLEND_TOTAL` |  |
| `NOT_DECLARED` |  |

Any value not listed here is not allowed in this release.

## Used by

- `ComponentLineProperties`.`amountReferent`
