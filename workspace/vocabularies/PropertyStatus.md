---
id: "enum:PropertyStatus"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L321-L326"]
aliases: ["property status"]
capabilities: ["get"]
cardDigest: "sha256:d501d9e7becde814ade385415f694a68d22e522d007485744811a2fa4ae5ca2c"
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
