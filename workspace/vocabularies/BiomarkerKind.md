---
id: "enum:BiomarkerKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L60-L70"]
aliases: ["biomarker kind"]
capabilities: ["get"]
cardDigest: "sha256:d15c2619f8a438b9903993c680154164b0102c78b67a4200621987047121dc73"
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
