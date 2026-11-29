---
id: "union:LegalStatusSubject"
kind: "union"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L339-L339"]
aliases: ["legal status subject"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:eaf6660b12bc0375d8e0d0621489801e2b70c27b9b30f212c2a28320ed9771c7"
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
