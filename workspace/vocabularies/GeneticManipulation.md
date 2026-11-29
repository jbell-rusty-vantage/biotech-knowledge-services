---
id: "enum:GeneticManipulation"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L131-L137"]
aliases: ["genetic manipulation"]
capabilities: ["get"]
cardDigest: "sha256:548707e907cac1f7a47412fbc98395aff62fde10ac0e04738324456ce0e5f1b6"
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
