---
id: "enum:MetricDefinitionSource"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L89-L94"]
aliases: ["metric definition source"]
capabilities: ["get"]
cardDigest: "sha256:a221592ac09a157bf3ac04d9a73b8535675db6c9958b9a2e8a4ad70478da81ef"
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
