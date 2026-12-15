---
id: "enum:ConstituentKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L151-L156"]
aliases: ["constituent kind"]
capabilities: ["get"]
cardDigest: "sha256:130be0f8b6ad4a3375976695f2b50183acd60871f95decc81b0f5a35db0e6f41"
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
