---
id: "enum:OutcomeKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L155-L162"]
aliases: ["outcome kind"]
capabilities: ["get"]
cardDigest: "sha256:954f035556384d8f32cca1e6a4f1dad8e3859e319687e1c2b3793b83bf16667f"
---
# Enum OutcomeKind

Kind of Outcome concept (study-independent endpoint concept; study-specific measures are D3 OutcomeDefinitions).

Id `enum:OutcomeKind` · module [D2](../modules/D2.md) · 6 values · used by 1 fields · raw SDL [sdl:OutcomeKind](../sdl/OutcomeKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `SURVIVAL` |  |
| `CLINICAL_EVENT` |  |
| `FUNCTIONAL_PERFORMANCE` |  |
| `PATIENT_REPORTED` |  |
| `PHYSIOLOGICAL_STATE` |  |
| `COMPOSITE` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Outcome](../nodes/Outcome.md).`outcomeKind`
