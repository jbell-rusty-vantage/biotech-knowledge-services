---
id: "enum:EvidenceFacet"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L369-L375"]
aliases: ["evidence facet"]
capabilities: ["get"]
cardDigest: "sha256:b68ffbaf0270413323e979e10f5dce18eaf07f3899d36c6873a71b3431965e4a"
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
