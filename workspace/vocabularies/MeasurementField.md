---
id: "enum:MeasurementField"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L37-L57"]
aliases: ["measurement field"]
capabilities: ["get"]
cardDigest: "sha256:6d9d302516186919a37638297bee67b68be67a064c446a51b793f4646b47f416"
---
# Enum MeasurementField

Which descriptive fields a source was checked for and did NOT report (00-DIRECTIVE finding: 'not reported' is the normal value on public artifacts). A field listed here is null by design; a null field not listed is not yet extracted. Two records whose identity fields are NOT_REPORTED never merge (identity includes the source capture). PERFORMING_LAB means no captured source names the performing laboratory (site); an organization-level PERFORMED_BY_LAB edge may still exist as a curator inference: an asserted edge whose Assertion names the asserter and the rule, basisKind CURATOR_CLASSIFICATION (R-26). Shared by every D4 type: `notReported: [MeasurementField!]`.

Id `enum:MeasurementField` · module [D4](../modules/D4.md) · 19 values · used by 6 fields · raw SDL [sdl:MeasurementField](../sdl/MeasurementField.graphql)

## Values (19)

| value | description |
| --- | --- |
| `METHOD_PRINCIPLE` |  |
| `INSTRUMENT_MODEL` |  |
| `REAGENT_KIT` |  |
| `SOFTWARE_VERSION` |  |
| `SPECIMEN` |  |
| `CALIBRATION_TRACEABILITY` |  |
| `PERFORMING_LAB` |  |
| `UNIT` |  |
| `MEASURAND_SYSTEM` |  |
| `METRIC_METHOD` |  |
| `VERSION_LABEL` |  |
| `INPUT_PLATFORM` |  |
| `INPUT_FEATURES` |  |
| `TRAINING_POPULATION` |  |
| `RELIABILITY` |  |
| `INTERVAL_DERIVATION` |  |
| `INTERVAL_PARTITION` |  |
| `EFFECTIVE_DATE` |  |
| `FIRMWARE_VERSION` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Metric](../nodes/Metric.md).`notReported`
- [LabTest](../nodes/LabTest.md).`notReported`
- [AssayVersion](../nodes/AssayVersion.md).`notReported`
- [AlgorithmVersion](../nodes/AlgorithmVersion.md).`notReported`
- [ReferenceIntervalVersion](../nodes/ReferenceIntervalVersion.md).`notReported`
- [Device](../nodes/Device.md).`notReported`
