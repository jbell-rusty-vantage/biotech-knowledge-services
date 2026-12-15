---
id: "enum:SubstanceClass"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L72-L81"]
aliases: ["substance class"]
capabilities: ["get"]
cardDigest: "sha256:950f07f9bd9a59ba727cec28d9fa389f997b1cc2b013aacb73ded9361eeb3f61"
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
