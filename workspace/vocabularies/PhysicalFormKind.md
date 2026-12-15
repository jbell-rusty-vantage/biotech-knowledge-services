---
id: "enum:PhysicalFormKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L95-L100"]
aliases: ["physical form kind"]
capabilities: ["get"]
cardDigest: "sha256:823c3ee6ab35ea70cf84ae66a9c549cc63a6488d924cb3f6f71b2f25998cc6e9"
---
# Enum PhysicalFormKind

Physical (solid-state or particle) form the structure authority does not register as a separate substance (absorbs the pinned ChemicalForm node).

Id `enum:PhysicalFormKind` · module [D1](../modules/D1.md) · 4 values · used by 1 fields · raw SDL [sdl:PhysicalFormKind](../sdl/PhysicalFormKind.graphql)

## Values (4)

| value | description |
| --- | --- |
| `CRYSTAL_FORM` |  |
| `AMORPHOUS_FORM` |  |
| `PARTICLE_SIZE_GRADE` |  |
| `OTHER_PHYSICAL_FORM` |  |

Any value not listed here is not allowed in this release.

## Used by

- [IngredientMaterial](../nodes/IngredientMaterial.md).`physicalForm`
