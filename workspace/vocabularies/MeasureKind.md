---
id: "enum:MeasureKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L210-L219"]
aliases: ["measure kind"]
capabilities: ["get"]
cardDigest: "sha256:3dfbc3f28d4f7ed2f5cbe7e7688dfbfac527f0d5f3f2359cff713b96e55a704e"
---
# Enum MeasureKind

What kind of measure an outcome is (FDA COA taxonomy plus clinical events, survival and adverse events).

Id `enum:MeasureKind` · module [D3](../modules/D3.md) · 8 values · used by 1 fields · raw SDL [sdl:MeasureKind](../sdl/MeasureKind.graphql)

## Values (8)

| value | description |
| --- | --- |
| `BIOMARKER` |  |
| `PERFORMANCE_OUTCOME` |  |
| `PATIENT_REPORTED_OUTCOME` |  |
| `CLINICIAN_REPORTED_OUTCOME` |  |
| `OBSERVER_REPORTED_OUTCOME` |  |
| `CLINICAL_EVENT` |  |
| `SURVIVAL` |  |
| `ADVERSE_EVENT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [OutcomeDefinition](../nodes/OutcomeDefinition.md).`measureKind`
