---
id: "enum:CompartmentKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L111-L122"]
aliases: ["compartment kind"]
capabilities: ["get"]
cardDigest: "sha256:61817c916face1a9010576e086ff1e202ea78ccbe3f73de8b2e77ff2abc9328e"
---
# Enum CompartmentKind

Kind of compartment measured (replaces the pinned AnatomicalContext and Organ nodes; exact term in compartmentOntologyId).

Id `enum:CompartmentKind` · module [D2](../modules/D2.md) · 9 values · used by 1 fields · raw SDL [sdl:CompartmentKind](../sdl/CompartmentKind.graphql)

## Values (9)

| value | description |
| --- | --- |
| `WHOLE_ORGANISM` |  |
| `ORGAN` |  |
| `TISSUE` |  |
| `CELL_TYPE` |  |
| `CELL_LINE` |  |
| `BODY_FLUID` | Blood, plasma, serum, urine, CSF: the specimen matrix a D4 Metric also names. |
| `SUBCELLULAR` |  |
| `CELL_FREE` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [MechanismEvidenceContext](../nodes/MechanismEvidenceContext.md).`compartmentKind`
