---
id: "enum:SpecPeriod"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L265-L270"]
aliases: ["spec period"]
capabilities: ["get"]
cardDigest: "sha256:c51473af98162418dce4a6d42fbbe0487047ef8442bb5db2d782021fc3df3ffd"
---
# Enum SpecPeriod

Period a criterion applies to: release limit, shelf-life limit, both.

Id `enum:SpecPeriod` · module [D8](../modules/D8.md) · 4 values · used by 1 fields · raw SDL [sdl:SpecPeriod](../sdl/SpecPeriod.graphql)

## Values (4)

| value | description |
| --- | --- |
| `RELEASE` |  |
| `SHELF_LIFE` |  |
| `BOTH` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [QualityResult](../nodes/QualityResult.md).`specPeriod`
