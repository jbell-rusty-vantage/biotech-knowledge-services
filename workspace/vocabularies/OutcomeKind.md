---
id: "enum:OutcomeKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L155-L162"]
aliases: ["outcome kind"]
capabilities: ["get"]
cardDigest: "sha256:ededab28fb94fb909b3ec32def6cdb3c1db567e9fdde847a04edcc7da57f0aca"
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
