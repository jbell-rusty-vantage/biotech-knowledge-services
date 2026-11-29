---
id: "union:MechanismModulator"
kind: "union"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L238-L238"]
aliases: ["mechanism modulator"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:d74f4d67232ccfffed164cff6f78d886ed1a0ffcf3eac3bd274ab58ae37e3bea"
---
# Union MechanismModulator

Who can be projected as affecting a mechanism: a D1 substance (rolled up to active moiety) or a D5 non-substance intervention.

Id `union:MechanismModulator` · module [D2](../modules/D2.md) · 2 members · raw SDL [sdl:MechanismModulator](../sdl/MechanismModulator.graphql)

## Members

- [ChemicalSubstance](../nodes/ChemicalSubstance.md) — Purpose: a chemical substance at the granularity of its FDA GSRS substance record — salts, esters, hydrates and the fre…
- [Intervention](../nodes/Intervention.md) — Purpose: an intervention CONCEPT that is not simply a substance or a product: a practice (morning sunlight viewing, sau…

## Used by

- [Mechanism](../nodes/Mechanism.md).`affectedBy`
