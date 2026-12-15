---
id: "enum:ComponentLineRole"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L179-L190"]
aliases: ["component line role"]
capabilities: ["get"]
cardDigest: "sha256:d20f835bb7e902af7b17c91d6b98a79c926a8a6f4f399c34f9d8f0d4766186a3"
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
