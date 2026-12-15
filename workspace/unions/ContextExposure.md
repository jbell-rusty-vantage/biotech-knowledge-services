---
id: "union:ContextExposure"
kind: "union"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L241-L241"]
aliases: ["context exposure"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:67e4b68dbc0b6798163b78c3a18b4cf1596bfc1379bb82fca1bc32754f52e5e3"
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
