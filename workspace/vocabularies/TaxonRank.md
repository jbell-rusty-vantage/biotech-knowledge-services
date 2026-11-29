---
id: "enum:TaxonRank"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L169-L179"]
aliases: ["taxon rank"]
capabilities: ["get"]
cardDigest: "sha256:185ca4aa84ec8d415d7978715cc678f9ec1625f4152eb63cb5575fd8b84c2623"
---
# Enum TaxonRank

Taxonomic rank (NCBI Taxonomy treats a strain as rank 'strain', e.g. taxid 568703 under species 47715).

Id `enum:TaxonRank` · module [D1](../modules/D1.md) · 9 values · used by 1 fields · raw SDL [sdl:TaxonRank](../sdl/TaxonRank.graphql)

## Values (9)

| value | description |
| --- | --- |
| `FAMILY` |  |
| `GENUS` |  |
| `SPECIES` |  |
| `SUBSPECIES` |  |
| `VARIETY` |  |
| `FORMA` |  |
| `CULTIVAR` |  |
| `STRAIN` |  |
| `OTHER_RANK` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Taxon](../nodes/Taxon.md).`rank`
