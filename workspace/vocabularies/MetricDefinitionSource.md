---
id: "enum:MetricDefinitionSource"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L89-L94"]
aliases: ["metric definition source"]
capabilities: ["get"]
cardDigest: "sha256:ae8f140dc6321e2e83721e0afe4b19e3019b3f0e188ea1bf15440474b9b35591"
---
# Enum MetricDefinitionSource

Who defines the Metric: a terminology (LOINC), a vendor, a publication, or BellLabs (when no standard code exists).

Id `enum:MetricDefinitionSource` · module [D4](../modules/D4.md) · 4 values · used by 1 fields · raw SDL [sdl:MetricDefinitionSource](../sdl/MetricDefinitionSource.graphql)

## Values (4)

| value | description |
| --- | --- |
| `LOINC` |  |
| `VENDOR` |  |
| `PUBLICATION` |  |
| `BELLLABS` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Metric](../nodes/Metric.md).`definitionSource`
