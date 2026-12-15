---
id: "enum:ModelOrganism"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L82-L96"]
aliases: ["model organism"]
capabilities: ["get"]
cardDigest: "sha256:b3f650f28a5ac2ec321d0bb35aacac5e89a05aa8bb52d3c435f71ed4df0b363d"
---
# Enum ModelOrganism

Organism class of an evidence context or molecular entity (replaces the pinned Species node; exact taxon in ncbiTaxonId).

Id `enum:ModelOrganism` · module [D2](../modules/D2.md) · 12 values · used by 2 fields · raw SDL [sdl:ModelOrganism](../sdl/ModelOrganism.graphql)

## Values (12)

| value | description |
| --- | --- |
| `HUMAN` |  |
| `NONHUMAN_PRIMATE` |  |
| `MOUSE` |  |
| `RAT` |  |
| `DOG` |  |
| `OTHER_MAMMAL` |  |
| `ZEBRAFISH` |  |
| `FLY` |  |
| `WORM` |  |
| `YEAST` |  |
| `OTHER` |  |
| `NOT_APPLICABLE` | Cell-free or in-silico contexts with no organism. |

Any value not listed here is not allowed in this release.

## Used by

- [MolecularEntity](../nodes/MolecularEntity.md).`organism`
- [MechanismEvidenceContext](../nodes/MechanismEvidenceContext.md).`organism`
