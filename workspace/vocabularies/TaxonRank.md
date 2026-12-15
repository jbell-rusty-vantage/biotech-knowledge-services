---
id: "enum:TaxonRank"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L169-L179"]
aliases: ["taxon rank"]
capabilities: ["get"]
cardDigest: "sha256:95bed53f947423430aa259822071157cc53cd32291b4b24986c42f8b76c8a489"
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
