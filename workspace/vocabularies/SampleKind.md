---
id: "enum:SampleKind"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L281-L287"]
aliases: ["sample kind"]
capabilities: ["get"]
cardDigest: "sha256:e35f02a4944d415c8ae0a08291d767a8e6527bfd490e58f7b8628bba64f49cb6"
---
# Enum SampleKind

What was tested (replaces pinned TestSample node type).

Id `enum:SampleKind` · module [D8](../modules/D8.md) · 5 values · used by 1 fields · raw SDL [sdl:SampleKind](../sdl/SampleKind.graphql)

## Values (5)

| value | description |
| --- | --- |
| `LOT_RETAIN` |  |
| `RETAIL_PURCHASE` |  |
| `INGREDIENT_MATERIAL` |  |
| `FINISHED_PRODUCT_UNSPECIFIED` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [QualityResult](../nodes/QualityResult.md).`sampleKind`
