---
id: "enum:PassFailVerdict"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L273-L278"]
aliases: ["pass fail verdict"]
capabilities: ["get"]
cardDigest: "sha256:6b8b1dd4cf11925dd1fde1c8a6f470aa284d16bd0612b79f2870e137e8bd57b2"
---
# Enum PassFailVerdict

Verdict as printed by the source next to a result (pinned PassFailVerdict plus NOT_STATED). An evaluated verdict is a kernel Assessment, never this field.

Id `enum:PassFailVerdict` · module [D8](../modules/D8.md) · 4 values · used by 1 fields · raw SDL [sdl:PassFailVerdict](../sdl/PassFailVerdict.graphql)

## Values (4)

| value | description |
| --- | --- |
| `CONFORMS` |  |
| `DOES_NOT_CONFORM` |  |
| `INDETERMINATE` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [QualityResult](../nodes/QualityResult.md).`statedVerdict`
