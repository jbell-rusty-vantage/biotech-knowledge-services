---
id: "enum:BiomarkerKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L60-L70"]
aliases: ["biomarker kind"]
capabilities: ["get"]
cardDigest: "sha256:41adc4dfdb9c17c3ca07ae9a613cd339609e6ca2994608eb371fcc0e89ea8bec"
---
# Enum BiomarkerKind

What kind of biological referent a Biomarker is.

Id `enum:BiomarkerKind` · module [D4](../modules/D4.md) · 9 values · used by 1 fields · raw SDL [sdl:BiomarkerKind](../sdl/BiomarkerKind.graphql)

## Values (9)

| value | description |
| --- | --- |
| `METABOLITE` |  |
| `PROTEIN` |  |
| `PROTEIN_MODIFICATION` |  |
| `CELL_POPULATION` |  |
| `DNA_METHYLATION_PATTERN` |  |
| `GLYCAN_PROFILE` |  |
| `PHYSIOLOGICAL_SIGNAL` |  |
| `COMPOSITE_AGING_INDEX` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Biomarker](../nodes/Biomarker.md).`biomarkerKind`
