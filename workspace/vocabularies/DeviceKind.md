---
id: "enum:DeviceKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L251-L262"]
aliases: ["device kind"]
capabilities: ["get"]
cardDigest: "sha256:96d9c4cb38e93300f8bf6d30c81c8ae1b52c58133e60331571397f9ca35cff2a"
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
