---
id: "union:FoodComponentTarget"
kind: "union"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D12.graphql#L143-L143"]
aliases: ["food component target"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:84e46109990a47e3a0c34d261a97a3f9a9a956bc83dff28a11b2e3e5e2d0e3d1"
---
# Union FoodComponentTarget

Composition targets of FOOD_CONTAINS (2, both D1): a structure-defined substance (hydroxytyrosol, acrylamide) or a nutrient/class concept (energy, protein, vitamin B6, total polyphenols).

Id `union:FoodComponentTarget` · module [D12](../modules/D12.md) · 2 members · raw SDL [sdl:FoodComponentTarget](../sdl/FoodComponentTarget.graphql)

## Members

- [ChemicalSubstance](../nodes/ChemicalSubstance.md) — Purpose: a chemical substance at the granularity of its FDA GSRS substance record — salts, esters, hydrates and the fre…
- [Constituent](../nodes/Constituent.md) — Purpose: a component concept with no single defined structure — a NUTRIENT with its own declaration convention ("vitami…

## Used by

- [FoodItem](../nodes/FoodItem.md).`components`
