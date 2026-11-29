---
id: "enum:DiscontinuationScope"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D13.graphql#L108-L112"]
aliases: ["discontinuation scope"]
capabilities: ["get"]
cardDigest: "sha256:0704aaf4bd540e54119e9902cec7213c0d454739010fdeba53241f904b237e53"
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
