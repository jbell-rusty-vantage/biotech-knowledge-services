---
id: "enum:EvidenceFacet"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L369-L375"]
aliases: ["evidence facet"]
capabilities: ["get"]
cardDigest: "sha256:53f70fa013728f79ca1c48a0c0b7c60e4acadfd4086181f4c80b6dcd6eea6bc4"
---
# Enum EvidenceFacet

verification.v1 VerificationMetricObservation evidence binding facet (which part of a metric the span evidences).

Id `enum:EvidenceFacet` · module [K](../modules/K.md) · 5 values · used by 1 fields · raw SDL [sdl:EvidenceFacet](../sdl/EvidenceFacet.graphql)

## Values (5)

| value | description |
| --- | --- |
| `VALUE` |  |
| `UNIT` |  |
| `IDENTITY` |  |
| `PERIOD_START` |  |
| `PERIOD_END` |  |

Any value not listed here is not allowed in this release.

## Used by

- `EvidenceEdgeProperties`.`facet`
