---
id: "enum:AssertionKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L215-L221"]
aliases: ["assertion kind"]
capabilities: ["get"]
cardDigest: "sha256:cd6ca7d892b6737280a9a4c595c3821b77fdb17d1abefdc4203749725d98ae2d"
---
# Enum AssertionKind

verification.v1 AssertionKindSchema minus report_assertion (report assertions live in the sealed report ledger, not the graph). CLAIM = a claim occurrence.

Id `enum:AssertionKind` · module [K](../modules/K.md) · 5 values · used by 1 fields · raw SDL [sdl:AssertionKind](../sdl/AssertionKind.graphql)

## Values (5)

| value | description |
| --- | --- |
| `FIELD` |  |
| `CLAIM` |  |
| `METRIC` |  |
| `RELATIONSHIP` |  |
| `COMPUTATION` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assertion](../nodes/Assertion.md).`assertionKind`
