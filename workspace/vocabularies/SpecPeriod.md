---
id: "enum:SpecPeriod"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L265-L270"]
aliases: ["spec period"]
capabilities: ["get"]
cardDigest: "sha256:1829de1bf0db2bf20caad773898a2536c24ef6289adeaaea135358420420c2c5"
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
