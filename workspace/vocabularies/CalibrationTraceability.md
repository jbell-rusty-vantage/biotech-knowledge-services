---
id: "enum:CalibrationTraceability"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L183-L190"]
aliases: ["calibration traceability"]
capabilities: ["get"]
cardDigest: "sha256:fe304e8ae97dfa4926ce686d2da6306009d96269094d3757102f1597fe0097ed"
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
