---
id: "enum:SubstanceClass"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L72-L81"]
aliases: ["substance class"]
capabilities: ["get"]
cardDigest: "sha256:514f00f88233874f884f87f9697259bd6c375025291292c6ac124990bbf93d47"
---
# Enum SubstanceClass

FDA GSRS substance class of the defining record (structurally diverse covers plant parts and extracts GSRS registers, e.g. WITHANIA SOMNIFERA ROOT).

Id `enum:SubstanceClass` · module [D1](../modules/D1.md) · 8 values · used by 1 fields · raw SDL [sdl:SubstanceClass](../sdl/SubstanceClass.graphql)

## Values (8)

| value | description |
| --- | --- |
| `CHEMICAL` |  |
| `PROTEIN` |  |
| `NUCLEIC_ACID` |  |
| `POLYMER` |  |
| `STRUCTURALLY_DIVERSE` |  |
| `MIXTURE` |  |
| `CONCEPT` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ChemicalSubstance](../nodes/ChemicalSubstance.md).`substanceClass`
