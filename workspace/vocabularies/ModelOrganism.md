---
id: "enum:ModelOrganism"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L82-L96"]
aliases: ["model organism"]
capabilities: ["get"]
cardDigest: "sha256:c8d637c37cba25d8f04cd9982847570e41321cc17f5f72ef47fddc73bc370d9f"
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
