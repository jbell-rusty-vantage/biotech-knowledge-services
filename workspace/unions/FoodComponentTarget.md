---
id: "union:FoodComponentTarget"
kind: "union"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D12.graphql#L143-L143"]
aliases: ["food component target"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:5903b0c361caa0fb957509d93401d5fb4bad8be0a7c5bea7aabd30a20a5ea981"
---
# Union FoodComponentTarget

Composition targets of FOOD_CONTAINS (2, both D1): a structure-defined substance (hydroxytyrosol, acrylamide) or a nutrient/class concept (energy, protein, vitamin B6, total polyphenols).

Id `union:FoodComponentTarget` · module [D12](../modules/D12.md) · 2 members · raw SDL [sdl:FoodComponentTarget](../sdl/FoodComponentTarget.graphql)

## Members

- [ChemicalSubstance](../nodes/ChemicalSubstance.md) — Purpose: a chemical substance at the granularity of its FDA GSRS substance record — salts, esters, hydrates and the fre…
- [Constituent](../nodes/Constituent.md) — Purpose: a component concept with no single defined structure — a NUTRIENT with its own declaration convention ("vitami…

## Used by

- [FoodItem](../nodes/FoodItem.md).`components`
