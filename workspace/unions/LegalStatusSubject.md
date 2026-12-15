---
id: "union:LegalStatusSubject"
kind: "union"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L339-L339"]
aliases: ["legal status subject"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:48b6f515ff6cdd3ea8fa43322404577c6c631f951393247fc99a1aa3841e3fa9"
---
# Union LegalStatusSubject

What a legal standing is the standing of. 4 members; a device clearance is the standing of the Product that DELIVERS the Device (R-72).

Id `union:LegalStatusSubject` · module [D8](../modules/D8.md) · 4 members · raw SDL [sdl:LegalStatusSubject](../sdl/LegalStatusSubject.graphql)

## Members

- [ChemicalSubstance](../nodes/ChemicalSubstance.md) — Purpose: a chemical substance at the granularity of its FDA GSRS substance record — salts, esters, hydrates and the fre…
- [IngredientMaterial](../nodes/IngredientMaterial.md) — Purpose: the canonical identity of an actual material used as an ingredient or administered in a study — a supplier's g…
- [Product](../nodes/Product.md) — Purpose: the enduring marketed concept behind every variant, package and listing ("Tru Niagen", "AG1", "Big Mac"): what…
- [Patent](../nodes/Patent.md) — Purpose: one patent publication at one office (application, grant, reissue).

## Used by

- [LegalStatus](../nodes/LegalStatus.md).`statusOf`
