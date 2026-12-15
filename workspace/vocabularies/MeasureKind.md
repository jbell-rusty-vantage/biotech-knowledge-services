---
id: "enum:MeasureKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L212-L221"]
aliases: ["measure kind"]
capabilities: ["get"]
cardDigest: "sha256:73a2f044d8496553cbc93980a92f341a681ec1a75db1ac410a88d3378b00b690"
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
