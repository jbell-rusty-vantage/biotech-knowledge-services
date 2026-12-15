---
id: "enum:EvidenceIndependence"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L360-L366"]
aliases: ["evidence independence"]
capabilities: ["get"]
cardDigest: "sha256:757def2d3e992c0d77fc2db29a9522d899b3227100e959b44428133b8b88d90e"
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
