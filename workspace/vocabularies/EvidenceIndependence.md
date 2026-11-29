---
id: "enum:EvidenceIndependence"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L360-L366"]
aliases: ["evidence independence"]
capabilities: ["get"]
cardDigest: "sha256:075d3c98ba5bf5ce9860d56f9427cbb54d0f6b45c89e52fcd938930e9d1e147b"
---
# Enum EvidenceIndependence

verification.v1 SourceAuthorityVector.independence, per evidence edge (is the source independent of the asserter and the subject).

Id `enum:EvidenceIndependence` · module [K](../modules/K.md) · 5 values · used by 1 fields · raw SDL [sdl:EvidenceIndependence](../sdl/EvidenceIndependence.graphql)

## Values (5)

| value | description |
| --- | --- |
| `INDEPENDENT` |  |
| `SAME_ORGANIZATION` |  |
| `SELF_REPORTED` |  |
| `INTERESTED_PARTY` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- `EvidenceEdgeProperties`.`independence`
