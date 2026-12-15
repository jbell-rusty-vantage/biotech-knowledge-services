---
id: "enum:AmountReferent"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L193-L200"]
aliases: ["amount referent"]
capabilities: ["get"]
cardDigest: "sha256:3f7515deed2ba92af4a3c6aa03488903e5480b65373995988df6f0b8f341fc05"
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
