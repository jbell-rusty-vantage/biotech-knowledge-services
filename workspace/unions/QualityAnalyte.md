---
id: "union:QualityAnalyte"
kind: "union"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L345-L345"]
aliases: ["quality analyte"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:1938bff96de00eabec776714da0fb83800b9cbab23f505b4cb1e6ee33b303f39"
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
