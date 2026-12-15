---
id: "enum:MetricKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L73-L79"]
aliases: ["metric kind"]
capabilities: ["get"]
cardDigest: "sha256:bf88e81b9690f1bba47ce963ee950e041f9877400b09294fd9aaf5c3a010eca6"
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
