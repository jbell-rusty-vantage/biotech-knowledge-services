---
id: "enum:AssertionKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L215-L221"]
aliases: ["assertion kind"]
capabilities: ["get"]
cardDigest: "sha256:e7c75d4638617c11cb44e5aeeb3a610f0ee5d1fa280545efd84a3997107c9348"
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
