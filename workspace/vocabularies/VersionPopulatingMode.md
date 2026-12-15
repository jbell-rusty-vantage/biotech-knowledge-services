---
id: "enum:VersionPopulatingMode"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L106-L109"]
aliases: ["version populating mode"]
capabilities: ["get"]
cardDigest: "sha256:492605f6ba48fa805f1181f1e9da79c8f5bdd3bf53686ac7cb99f7c351a67266"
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
