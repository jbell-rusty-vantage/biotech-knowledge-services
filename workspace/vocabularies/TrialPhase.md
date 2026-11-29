---
id: "enum:TrialPhase"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L65-L74"]
aliases: ["trial phase"]
capabilities: ["get"]
cardDigest: "sha256:07fb3a55a3d6a60166d4072da5dd8151c3cba50b210cd681f27fce0761c581a0"
---
# Enum TrialPhase

Trial phase as registered (ClinicalTrials.gov vocabulary).

Id `enum:TrialPhase` · module [D3](../modules/D3.md) · 8 values · used by 2 fields · raw SDL [sdl:TrialPhase](../sdl/TrialPhase.graphql)

## Values (8)

| value | description |
| --- | --- |
| `NOT_APPLICABLE` |  |
| `EARLY_PHASE_1` |  |
| `PHASE_1` |  |
| `PHASE_1_2` |  |
| `PHASE_2` |  |
| `PHASE_2_3` |  |
| `PHASE_3` |  |
| `PHASE_4` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Study](../nodes/Study.md).`phase`
- [RegistrationVersion](../nodes/RegistrationVersion.md).`phase`
