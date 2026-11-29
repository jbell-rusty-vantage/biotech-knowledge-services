---
id: "enum:ComponentLineRole"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L179-L190"]
aliases: ["component line role"]
capabilities: ["get"]
cardDigest: "sha256:f4862783d0069781459ce12afb7010f46463601beab9cfa5094fb79226ae3b93"
---
# Enum ComponentLineRole

Role of one declared composition line (absorbs the pinned DeclarationKind values that are composition rows).

Id `enum:ComponentLineRole` · module [D6](../modules/D6.md) · 9 values · used by 1 fields · raw SDL [sdl:ComponentLineRole](../sdl/ComponentLineRole.graphql)

## Values (9)

| value | description |
| --- | --- |
| `ACTIVE_INGREDIENT` | Active ingredient of a drug panel (Drug Facts, prescribing information) (R-88). |
| `DIETARY_INGREDIENT` |  |
| `NUTRIENT` |  |
| `BLEND_TOTAL` |  |
| `BLEND_MEMBER` |  |
| `OTHER_INGREDIENT` |  |
| `SOURCE_INGREDIENT` |  |
| `SUB_COMPONENT` |  |
| `ENERGY` |  |

Any value not listed here is not allowed in this release.

## Used by

- `ComponentLineProperties`.`lineRole`
