---
id: "enum:SpecimenKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L165-L180"]
aliases: ["specimen kind"]
capabilities: ["get"]
cardDigest: "sha256:f01b724beeee872ead5fb8df05ac0b26b444704bcaf37685cf15250dc8cfdddb"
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
