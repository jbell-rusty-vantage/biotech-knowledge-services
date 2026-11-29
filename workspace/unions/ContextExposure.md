---
id: "union:ContextExposure"
kind: "union"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L241-L241"]
aliases: ["context exposure"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:9e17f122c30e58122f4dcfdaf73c062dd7eea5fb938565808cec9e1fba0ecf87"
---
# Union ContextExposure

What an evidence context's group was exposed to.

Id `union:ContextExposure` · module [D2](../modules/D2.md) · 3 members · raw SDL [sdl:ContextExposure](../sdl/ContextExposure.graphql)

## Members

- [ChemicalSubstance](../nodes/ChemicalSubstance.md) — Purpose: a chemical substance at the granularity of its FDA GSRS substance record — salts, esters, hydrates and the fre…
- [IngredientMaterial](../nodes/IngredientMaterial.md) — Purpose: the canonical identity of an actual material used as an ingredient or administered in a study — a supplier's g…
- [Intervention](../nodes/Intervention.md) — Purpose: an intervention CONCEPT that is not simply a substance or a product: a practice (morning sunlight viewing, sau…

## Used by

- [MechanismEvidenceContext](../nodes/MechanismEvidenceContext.md).`exposures`
