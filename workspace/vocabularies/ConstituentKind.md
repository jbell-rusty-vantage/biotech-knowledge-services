---
id: "enum:ConstituentKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L151-L156"]
aliases: ["constituent kind"]
capabilities: ["get"]
cardDigest: "sha256:003f41bcaa63ac65ba12030fd1acde98905fdd01582043a1956fa10c313a7657"
---
# Enum ConstituentKind

Kind of Constituent (absorbs the pinned Nutrient node as NUTRIENT).

Id `enum:ConstituentKind` · module [D1](../modules/D1.md) · 4 values · used by 1 fields · raw SDL [sdl:ConstituentKind](../sdl/ConstituentKind.graphql)

## Values (4)

| value | description |
| --- | --- |
| `NUTRIENT` |  |
| `CHEMICAL_CLASS` |  |
| `ANALYTICAL_MEASURAND` |  |
| `NON_SPECIFIC_FRACTION` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Constituent](../nodes/Constituent.md).`constituentKind`
