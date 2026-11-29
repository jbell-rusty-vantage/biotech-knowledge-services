---
id: "enum:OrganismGroup"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L182-L189"]
aliases: ["organism group"]
capabilities: ["get"]
cardDigest: "sha256:04d7160b71f15dc7c8621d3694fb0b72d1d687ddeb8d557e23198fce45bce166"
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
