---
id: "enum:PropertyStatus"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L321-L326"]
aliases: ["property status"]
capabilities: ["get"]
cardDigest: "sha256:91c5a980011a5e44fbb4eee85ba5791699872d1f2d0658b52d5814f820b48295"
---
# Enum PropertyStatus

verification.v1 PropertyObservation.status, for the five orthogonal properties.

Id `enum:PropertyStatus` · module [K](../modules/K.md) · 4 values · used by 6 fields · raw SDL [sdl:PropertyStatus](../sdl/PropertyStatus.graphql)

## Values (4)

| value | description |
| --- | --- |
| `SATISFIED` |  |
| `NOT_SATISFIED` |  |
| `UNKNOWN` |  |
| `NOT_ASSESSED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Adjudication](../nodes/Adjudication.md).`evidenceSupport`
- [Adjudication](../nodes/Adjudication.md).`worldCorrectness`
- [Adjudication](../nodes/Adjudication.md).`attributionFaithfulness`
- [Adjudication](../nodes/Adjudication.md).`sourceAuthority`
- [Adjudication](../nodes/Adjudication.md).`provenanceIntegrity`
- [Report](../nodes/Report.md).`worldCorrectness`
