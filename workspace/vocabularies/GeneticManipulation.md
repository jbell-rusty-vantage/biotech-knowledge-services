---
id: "enum:GeneticManipulation"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L131-L137"]
aliases: ["genetic manipulation"]
capabilities: ["get"]
cardDigest: "sha256:699d9da750cfb88879e70d8e2b1d77fcf691415ba65a0aa2d9406ddffb4f74f6"
---
# Enum GeneticManipulation

Genetic manipulation that defines the context when a gene, not a compound, is the exposure (Q-D2-20).

Id `enum:GeneticManipulation` · module [D2](../modules/D2.md) · 5 values · used by 1 fields · raw SDL [sdl:GeneticManipulation](../sdl/GeneticManipulation.graphql)

## Values (5)

| value | description |
| --- | --- |
| `NONE` |  |
| `LOSS_OF_FUNCTION` |  |
| `KNOCKDOWN` |  |
| `GAIN_OF_FUNCTION` |  |
| `VARIANT_CARRIER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [MechanismEvidenceContext](../nodes/MechanismEvidenceContext.md).`geneticManipulation`
