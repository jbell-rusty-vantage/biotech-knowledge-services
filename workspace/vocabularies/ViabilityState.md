---
id: "enum:ViabilityState"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L143-L148"]
aliases: ["viability state"]
capabilities: ["get"]
cardDigest: "sha256:d1a33e28050422ddce1a8876a6622bd2f1263e4a90da5651b991b59f8fe49e80"
---
# Enum ViabilityState

Viability of a microbial preparation as stated.

Id `enum:ViabilityState` · module [D1](../modules/D1.md) · 4 values · used by 1 fields · raw SDL [sdl:ViabilityState](../sdl/ViabilityState.graphql)

## Values (4)

| value | description |
| --- | --- |
| `VIABLE` |  |
| `VIABLE_SPORES` |  |
| `INACTIVATED` |  |
| `CELL_FRACTION_OR_LYSATE` |  |

Any value not listed here is not allowed in this release.

## Used by

- [IngredientMaterial](../nodes/IngredientMaterial.md).`viabilityState`
