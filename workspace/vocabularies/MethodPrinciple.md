---
id: "enum:MethodPrinciple"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L133-L147"]
aliases: ["method principle"]
capabilities: ["get"]
cardDigest: "sha256:f9d98281f49c72c9b9a482d83569cc4ba5eb646355a6e678a32a5a477d24b5df"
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
