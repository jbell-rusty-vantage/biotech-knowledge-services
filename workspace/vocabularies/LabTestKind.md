---
id: "enum:LabTestKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L105-L109"]
aliases: ["lab test kind"]
capabilities: ["get"]
cardDigest: "sha256:2802a5fb0f707864400f8f00a18d3fc3f3864311f49d485d1329bb77230e47b1"
---
# Enum LabTestKind

An orderable/purchasable test as offered: one analyte, a panel of tests, or a report computed by algorithms.

Id `enum:LabTestKind` · module [D4](../modules/D4.md) · 3 values · used by 1 fields · raw SDL [sdl:LabTestKind](../sdl/LabTestKind.graphql)

## Values (3)

| value | description |
| --- | --- |
| `SINGLE` |  |
| `PANEL` |  |
| `ALGORITHM_REPORT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LabTest](../nodes/LabTest.md).`testKind`
