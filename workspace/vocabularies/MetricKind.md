---
id: "enum:MetricKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L73-L79"]
aliases: ["metric kind"]
capabilities: ["get"]
cardDigest: "sha256:0d60c97bf2ecbae39e45d10613fc578067d1eeac4f4a5e4aa53d0bbaf46ec7d1"
---
# Enum MetricKind

What a Metric defines: a terminology measurand, an algorithm output, a device estimate, a calculated quantity or a model feature.

Id `enum:MetricKind` · module [D4](../modules/D4.md) · 5 values · used by 1 fields · raw SDL [sdl:MetricKind](../sdl/MetricKind.graphql)

## Values (5)

| value | description |
| --- | --- |
| `MEASURAND` |  |
| `ALGORITHM_OUTPUT` |  |
| `DEVICE_ESTIMATE` |  |
| `CALCULATED_QUANTITY` |  |
| `MODEL_FEATURE` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Metric](../nodes/Metric.md).`metricKind`
