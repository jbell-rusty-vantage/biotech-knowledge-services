---
id: "union:DeclaredComponentTarget"
kind: "union"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L81-L81"]
aliases: ["declared component target"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:4e23ffe58e8e3827ce30f1095f182526ef404080c2b50cd59daa47433ae5e929"
---
# Union DeclaredComponentTarget

What a declared composition line resolves to: a D1 ingredient material (incl. D1's unresolved-material sentinel), a D1 nutrient/constituent, or a D12 food item (prepared-food ingredient statements).

Id `union:DeclaredComponentTarget` · module [D6](../modules/D6.md) · 3 members · raw SDL [sdl:DeclaredComponentTarget](../sdl/DeclaredComponentTarget.graphql)

## Members

- [IngredientMaterial](../nodes/IngredientMaterial.md) — Purpose: the canonical identity of an actual material used as an ingredient or administered in a study — a supplier's g…
- [Constituent](../nodes/Constituent.md) — Purpose: a component concept with no single defined structure — a NUTRIENT with its own declaration convention ("vitami…
- [FoodItem](../nodes/FoodItem.md) — Purpose: a reference food concept as one composition or food-ontology source defines it, at the preparation it names ("…

## Used by

- [LabelVersion](../nodes/LabelVersion.md).`components`
