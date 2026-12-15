---
id: "enum:CompartmentKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L111-L122"]
aliases: ["compartment kind"]
capabilities: ["get"]
cardDigest: "sha256:ad22f6eb7cf3860a6fd5e4f12e129dd65a0e7b14df69e4083b8a4607edaeb109"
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
