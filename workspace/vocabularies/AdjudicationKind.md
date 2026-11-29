---
id: "enum:AdjudicationKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L305-L308"]
aliases: ["adjudication kind"]
capabilities: ["get"]
cardDigest: "sha256:464195d7363bc270caa75a4b8d42e0a5f4201bedfd5a8b59ba824c669840e4c4"
---
# Enum AdjudicationKind

CAPTURE_FIDELITY judges the record against its declared span (feeds Assertion.status); SUPPORT judges whether located evidence supports the proposition (world question; never changes status).

Id `enum:AdjudicationKind` · module [K](../modules/K.md) · 2 values · used by 1 fields · raw SDL [sdl:AdjudicationKind](../sdl/AdjudicationKind.graphql)

## Values (2)

| value | description |
| --- | --- |
| `CAPTURE_FIDELITY` |  |
| `SUPPORT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Adjudication](../nodes/Adjudication.md).`adjudicationKind`
