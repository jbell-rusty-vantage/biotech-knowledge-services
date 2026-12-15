---
id: "enum:DiagnosticResultKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L82-L86"]
aliases: ["diagnostic result kind"]
capabilities: ["get"]
cardDigest: "sha256:0bffa2d5fc6c05521ed94de8477901d5b68351cf510a61783e5a3a677626274f"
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
