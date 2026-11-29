---
id: "enum:SensingModality"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L265-L276"]
aliases: ["sensing modality"]
capabilities: ["get"]
cardDigest: "sha256:2533143600b814aa694b6ad4aa827f856116485c4260cbb802820b6a1780504e"
---
# Enum SensingModality

Sensing modality (absorbs pinned Modality and Sensor).

Id `enum:SensingModality` · module [D4](../modules/D4.md) · 10 values · used by 1 fields · raw SDL [sdl:SensingModality](../sdl/SensingModality.graphql)

## Values (10)

| value | description |
| --- | --- |
| `PPG` |  |
| `ECG` |  |
| `ACCELEROMETRY` |  |
| `SKIN_TEMPERATURE` |  |
| `ELECTRODERMAL` |  |
| `BIOIMPEDANCE` |  |
| `ELECTROCHEMICAL_GLUCOSE` |  |
| `OPTICAL_ABSORBANCE` |  |
| `FLUORESCENCE` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Device](../nodes/Device.md).`sensingModalities`
