---
id: "enum:ViabilityState"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L143-L148"]
aliases: ["viability state"]
capabilities: ["get"]
cardDigest: "sha256:62fd0f320e8f7673012f6652ac81be6e6648d89d57565e66963ce213bac33a2b"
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
