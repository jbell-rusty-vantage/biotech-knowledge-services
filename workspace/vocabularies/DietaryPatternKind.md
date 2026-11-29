---
id: "enum:DietaryPatternKind"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D12.graphql#L123-L128"]
aliases: ["dietary pattern kind"]
capabilities: ["get"]
cardDigest: "sha256:79d7608afa6603c2ffc1396becd4a298faa8eafc6ddba264818cf90fe5fde01e"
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
