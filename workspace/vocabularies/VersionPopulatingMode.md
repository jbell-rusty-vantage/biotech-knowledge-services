---
id: "enum:VersionPopulatingMode"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L106-L109"]
aliases: ["version populating mode"]
capabilities: ["get"]
cardDigest: "sha256:d59c8f1fe4eb4162fbd7396a6402c38f9fe47080bb5b5369508f351143271efc"
---
# Enum VersionPopulatingMode

How a RegistrationVersion entered the graph: captured by BellLabs (its own snapshot) or reconstructed from a dated history statement inside a later snapshot (ISRCTN 'Amended dd/mm/yyyy', editorial notes).

Id `enum:VersionPopulatingMode` · module [D3](../modules/D3.md) · 2 values · used by 1 fields · raw SDL [sdl:VersionPopulatingMode](../sdl/VersionPopulatingMode.graphql)

## Values (2)

| value | description |
| --- | --- |
| `OBSERVED` |  |
| `RECONSTRUCTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [RegistrationVersion](../nodes/RegistrationVersion.md).`populatingMode`
