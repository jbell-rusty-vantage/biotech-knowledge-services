---
id: "enum:DietaryPatternScope"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D12.graphql#L131-L137"]
aliases: ["dietary pattern scope"]
capabilities: ["get"]
cardDigest: "sha256:8625ff4d34f8df36a5f0f18979da81b783c8bef379815aa238ab3227a204f39d"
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
