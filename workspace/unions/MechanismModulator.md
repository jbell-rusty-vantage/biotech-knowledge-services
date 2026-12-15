---
id: "union:MechanismModulator"
kind: "union"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L238-L238"]
aliases: ["mechanism modulator"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:69e5001f30c46433a5a8008e5e7629a1b029acb0fc2e2cddb0d79f9646f95adb"
---
# Union MechanismModulator

Who can be projected as affecting a mechanism: a D1 substance (rolled up to active moiety) or a D5 non-substance intervention.

Id `union:MechanismModulator` · module [D2](../modules/D2.md) · 2 members · raw SDL [sdl:MechanismModulator](../sdl/MechanismModulator.graphql)

## Members

- [ChemicalSubstance](../nodes/ChemicalSubstance.md) — Purpose: a chemical substance at the granularity of its FDA GSRS substance record — salts, esters, hydrates and the fre…
- [Intervention](../nodes/Intervention.md) — Purpose: an intervention CONCEPT that is not simply a substance or a product: a practice (morning sunlight viewing, sau…

## Used by

- [Mechanism](../nodes/Mechanism.md).`affectedBy`
