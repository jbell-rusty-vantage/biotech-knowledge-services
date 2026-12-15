---
id: "enum:TrialPhase"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L65-L74"]
aliases: ["trial phase"]
capabilities: ["get"]
cardDigest: "sha256:4fb8fc0eb653d8d69255d4cbd23e6d1e52de142dc353ba7d630678c5ac4897ad"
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
