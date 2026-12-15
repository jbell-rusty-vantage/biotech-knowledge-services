---
id: "enum:OrganismGroup"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L182-L189"]
aliases: ["organism group"]
capabilities: ["get"]
cardDigest: "sha256:4b0b304239a0d3af25ea9f3133786a5d89b149ef0a16225c455d5a561ad0a321"
---
# Enum OrganismGroup

Coarse organism group of a Taxon (filters botanical vs microbial vs animal-source materials).

Id `enum:OrganismGroup` · module [D1](../modules/D1.md) · 6 values · used by 1 fields · raw SDL [sdl:OrganismGroup](../sdl/OrganismGroup.graphql)

## Values (6)

| value | description |
| --- | --- |
| `PLANT` |  |
| `FUNGUS` |  |
| `ALGA` |  |
| `BACTERIUM` |  |
| `ANIMAL` |  |
| `OTHER_ORGANISM` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Taxon](../nodes/Taxon.md).`organismGroup`
