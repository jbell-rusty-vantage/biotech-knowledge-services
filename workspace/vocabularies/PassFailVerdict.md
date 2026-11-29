---
id: "enum:PassFailVerdict"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L273-L278"]
aliases: ["pass fail verdict"]
capabilities: ["get"]
cardDigest: "sha256:e7ee1d9842f30b6e6a522b363459bd1cb00d488d9799049dfacc930a4a1ebec1"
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
