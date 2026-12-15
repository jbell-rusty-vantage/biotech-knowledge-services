---
id: "enum:LabTestKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L105-L109"]
aliases: ["lab test kind"]
capabilities: ["get"]
cardDigest: "sha256:4b14fe9e5d9ad735113b462336ba00de03ba6cfb3ea01d7bfe106d7430241ecb"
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
