---
id: "enum:DietaryPatternScope"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D12.graphql#L131-L137"]
aliases: ["dietary pattern scope"]
capabilities: ["get"]
cardDigest: "sha256:02e2dda0416c9001e57ac6a3975f14d659b0224755e271cb4815d59386f628a3"
---
# Enum DietaryPatternScope

Who defines the pattern and for what purpose; a filter, not a judgement.

Id `enum:DietaryPatternScope` · module [D12](../modules/D12.md) · 5 values · used by 1 fields · raw SDL [sdl:DietaryPatternScope](../sdl/DietaryPatternScope.graphql)

## Values (5)

| value | description |
| --- | --- |
| `GUIDELINE` |  |
| `TRIAL_ARM` |  |
| `POPULAR_DIET` |  |
| `COMMERCIAL_PROGRAM` |  |
| `POPULATION_DESCRIPTIVE` |  |

Any value not listed here is not allowed in this release.

## Used by

- [DietaryPattern](../nodes/DietaryPattern.md).`definitionScope`
