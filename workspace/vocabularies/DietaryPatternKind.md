---
id: "enum:DietaryPatternKind"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D12.graphql#L123-L128"]
aliases: ["dietary pattern kind"]
capabilities: ["get"]
cardDigest: "sha256:b591f6fa94500b7a205585e9a7159c82f2b16194502d90b871bccbb1f8be06c9"
---
# Enum DietaryPatternKind

What a dietary pattern constrains.

Id `enum:DietaryPatternKind` · module [D12](../modules/D12.md) · 4 values · used by 1 fields · raw SDL [sdl:DietaryPatternKind](../sdl/DietaryPatternKind.graphql)

## Values (4)

| value | description |
| --- | --- |
| `COMPOSITION` |  |
| `TIMING` |  |
| `ENERGY_RESTRICTION` |  |
| `MIXED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [DietaryPattern](../nodes/DietaryPattern.md).`patternKind`
