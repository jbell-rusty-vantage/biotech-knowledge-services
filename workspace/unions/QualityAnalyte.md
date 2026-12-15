---
id: "union:QualityAnalyte"
kind: "union"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L345-L345"]
aliases: ["quality analyte"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:950c564447c43117eb52e21e769af915d26cc7cdf4081dc2196a438e87ea21df"
---
# Union QualityAnalyte

What a quality result row measures or states. 3 members.

Id `union:QualityAnalyte` · module [D8](../modules/D8.md) · 3 members · raw SDL [sdl:QualityAnalyte](../sdl/QualityAnalyte.graphql)

## Members

- [ChemicalSubstance](../nodes/ChemicalSubstance.md) — Purpose: a chemical substance at the granularity of its FDA GSRS substance record — salts, esters, hydrates and the fre…
- [IngredientMaterial](../nodes/IngredientMaterial.md) — Purpose: the canonical identity of an actual material used as an ingredient or administered in a study — a supplier's g…
- [Constituent](../nodes/Constituent.md) — Purpose: a component concept with no single defined structure — a NUTRIENT with its own declaration convention ("vitami…

## Used by

- [QualityResult](../nodes/QualityResult.md).`analyte`
