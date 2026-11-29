---
id: "enum:DeviceKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L251-L262"]
aliases: ["device kind"]
capabilities: ["get"]
cardDigest: "sha256:43aca0276c32fe6cf24b0f6341cd05c7cdf5faad9860dfd0c63e857cad698f1c"
---
# Enum DeviceKind

Kind of device or instrument MODEL (absorbs pinned ToolOrInstrument).

Id `enum:DeviceKind` · module [D4](../modules/D4.md) · 10 values · used by 1 fields · raw SDL [sdl:DeviceKind](../sdl/DeviceKind.graphql)

## Values (10)

| value | description |
| --- | --- |
| `WEARABLE_RING` |  |
| `WEARABLE_WRIST` |  |
| `WEARABLE_CHEST_STRAP` |  |
| `CGM_SENSOR` |  |
| `HOME_METER` |  |
| `SMART_SCALE` |  |
| `LAB_ANALYZER` |  |
| `ARRAY_SCANNER` |  |
| `SEQUENCER` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Device](../nodes/Device.md).`deviceKind`
