---
id: "enum:PhysicalFormKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L95-L100"]
aliases: ["physical form kind"]
capabilities: ["get"]
cardDigest: "sha256:23455bba88432324f4812f1894fee8afc79111dfd27ad43bc78b992b9d917b52"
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
