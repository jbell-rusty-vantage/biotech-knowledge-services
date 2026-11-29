---
id: "union:PatternComponentTarget"
kind: "union"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D12.graphql#L140-L140"]
aliases: ["pattern component target"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:3c930269bcdfbf17a3cd577f861f15c974bdf86506e79f158304fb0e0641124d"
---
# Union PatternComponentTarget

Members a PATTERN_COMPONENT edge may point at (3: two D12 types and the D1 nutrient concept for 'limit added sugars').

Id `union:PatternComponentTarget` · module [D12](../modules/D12.md) · 3 members · raw SDL [sdl:PatternComponentTarget](../sdl/PatternComponentTarget.graphql)

## Members

- [FoodItem](../nodes/FoodItem.md) — Purpose: a reference food concept as one composition or food-ontology source defines it, at the preparation it names ("…
- [FoodCategory](../nodes/FoodCategory.md) — Purpose: a food group as one classification system defines it (NOVA group 4 "ultra-processed food and drink products";…
- [Constituent](../nodes/Constituent.md) — Purpose: a component concept with no single defined structure — a NUTRIENT with its own declaration convention ("vitami…

## Used by

- [DietaryPattern](../nodes/DietaryPattern.md).`components`
