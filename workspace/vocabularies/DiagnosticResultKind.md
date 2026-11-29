---
id: "enum:DiagnosticResultKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L82-L86"]
aliases: ["diagnostic result kind"]
capabilities: ["get"]
cardDigest: "sha256:56507f20742c8ffa6594c99b613823e20c2ac67f5ca18f1fc9c3b2e2ce24c4ec"
---
# Enum DiagnosticResultKind

Pinned DiagnosticResultKind: is a value measured, calculated from other values, or inferred by a model (DNAm surrogates, PPG-derived estimates).

Id `enum:DiagnosticResultKind` · module [D4](../modules/D4.md) · 3 values · used by 1 fields · raw SDL [sdl:DiagnosticResultKind](../sdl/DiagnosticResultKind.graphql)

## Values (3)

| value | description |
| --- | --- |
| `MEASURED` |  |
| `CALCULATED` |  |
| `INFERRED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Metric](../nodes/Metric.md).`defaultResultKind`
