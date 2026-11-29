---
id: "enum:MethodPrinciple"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L133-L147"]
aliases: ["method principle"]
capabilities: ["get"]
cardDigest: "sha256:2aa1ac21d589986f6de3c935445c1cfe208bc19794b6d2993cbcd521f2d77f82"
---
# Enum MethodPrinciple

Method principle (absorbs pinned MeasurementMethod).

Id `enum:MethodPrinciple` · module [D4](../modules/D4.md) · 13 values · used by 1 fields · raw SDL [sdl:MethodPrinciple](../sdl/MethodPrinciple.graphql)

## Values (13)

| value | description |
| --- | --- |
| `IMMUNOASSAY_TURBIDIMETRIC` |  |
| `IMMUNOASSAY_OTHER` |  |
| `ION_EXCHANGE_HPLC` |  |
| `BORONATE_AFFINITY` |  |
| `ENZYMATIC` |  |
| `CAPILLARY_ELECTROPHORESIS` |  |
| `LC_MS` |  |
| `DNA_METHYLATION_ARRAY` |  |
| `DNA_METHYLATION_SEQUENCING` |  |
| `GLYCAN_CHROMATOGRAPHY` |  |
| `ELECTROCHEMICAL_SENSOR` |  |
| `OPTICAL_SENSOR` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [AssayVersion](../nodes/AssayVersion.md).`methodPrinciple`
