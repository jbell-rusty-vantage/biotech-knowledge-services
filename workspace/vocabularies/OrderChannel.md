---
id: "enum:OrderChannel"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L112-L117"]
aliases: ["order channel"]
capabilities: ["get"]
cardDigest: "sha256:804baaaf0ab90e178015cdb39de54a1a0551123db8de2896284a1468fe0ec1ab"
---
# Enum OrderChannel

How a test is ordered.

Id `enum:OrderChannel` · module [D4](../modules/D4.md) · 4 values · used by 1 fields · raw SDL [sdl:OrderChannel](../sdl/OrderChannel.graphql)

## Values (4)

| value | description |
| --- | --- |
| `CLINICIAN_ORDERED` |  |
| `DIRECT_TO_CONSUMER` |  |
| `BOTH` |  |
| `RESEARCH_USE_ONLY` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LabTest](../nodes/LabTest.md).`orderChannel`
