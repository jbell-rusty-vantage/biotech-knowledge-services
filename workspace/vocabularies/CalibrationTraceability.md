---
id: "enum:CalibrationTraceability"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L183-L190"]
aliases: ["calibration traceability"]
capabilities: ["get"]
cardDigest: "sha256:5aeab99d5b3c8ec3ebbd9c447f3515cb8b30782ed9f59de8f1a329977c695494"
---
# Enum CalibrationTraceability

Metrological traceability the calibration claims (absorbs pinned ReferenceSystem).

Id `enum:CalibrationTraceability` · module [D4](../modules/D4.md) · 6 values · used by 1 fields · raw SDL [sdl:CalibrationTraceability](../sdl/CalibrationTraceability.graphql)

## Values (6)

| value | description |
| --- | --- |
| `NGSP` |  |
| `IFCC_RMP` |  |
| `JDS_JSCC` |  |
| `CDC_CRMLN` |  |
| `MANUFACTURER_ONLY` |  |
| `NONE_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [AssayVersion](../nodes/AssayVersion.md).`calibrationTraceability`
