---
id: "enum:DiscontinuationScope"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D13.graphql#L108-L112"]
aliases: ["discontinuation scope"]
capabilities: ["get"]
cardDigest: "sha256:d580fc593d65e62a09409df0d48b373e3ae40c69a937374463f9055d22fcb5bc"
---
# Enum DiscontinuationScope

How much a PROGRAM_DISCONTINUATION stops: one trial, the whole program, or the company (wind-down, dissolution).

Id `enum:DiscontinuationScope` · module [D13](../modules/D13.md) · 3 values · used by 1 fields · raw SDL [sdl:DiscontinuationScope](../sdl/DiscontinuationScope.graphql)

## Values (3)

| value | description |
| --- | --- |
| `TRIAL` |  |
| `PROGRAM` |  |
| `COMPANY` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Event](../nodes/Event.md).`discontinuationScope`
