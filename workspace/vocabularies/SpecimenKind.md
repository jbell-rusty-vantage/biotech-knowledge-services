---
id: "enum:SpecimenKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L165-L180"]
aliases: ["specimen kind"]
capabilities: ["get"]
cardDigest: "sha256:532c03592e20aae652caa8147d854781bea191b754af0b6a967cd80af64cccf5"
---
# Enum SpecimenKind

Specimen type (absorbs pinned Specimen; ontology ids ride beside it in specimenOntologyIds).

Id `enum:SpecimenKind` · module [D4](../modules/D4.md) · 14 values · used by 1 fields · raw SDL [sdl:SpecimenKind](../sdl/SpecimenKind.graphql)

## Values (14)

| value | description |
| --- | --- |
| `WHOLE_BLOOD` |  |
| `SERUM` |  |
| `PLASMA` |  |
| `RED_BLOOD_CELLS` |  |
| `PBMC` |  |
| `DRIED_BLOOD_SPOT` |  |
| `CAPILLARY_BLOOD` |  |
| `SALIVA` |  |
| `BUCCAL_CELLS` |  |
| `URINE` |  |
| `STOOL` |  |
| `INTERSTITIAL_FLUID` |  |
| `TISSUE_BIOPSY` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [AssayVersion](../nodes/AssayVersion.md).`specimenKinds`
