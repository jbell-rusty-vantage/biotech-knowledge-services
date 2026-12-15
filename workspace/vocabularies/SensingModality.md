---
id: "enum:SensingModality"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L265-L276"]
aliases: ["sensing modality"]
capabilities: ["get"]
cardDigest: "sha256:c39f8b4400ca17dc91415b5ea465d4c59ab13528302ec88e7500e44e84c2c85f"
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
