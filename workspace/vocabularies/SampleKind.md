---
id: "enum:SampleKind"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L281-L287"]
aliases: ["sample kind"]
capabilities: ["get"]
cardDigest: "sha256:badd8931e02b5852efee7bbdef63ea358d78c48588b188f003d0cae64765d407"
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
