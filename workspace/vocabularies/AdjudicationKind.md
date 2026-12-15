---
id: "enum:AdjudicationKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L305-L308"]
aliases: ["adjudication kind"]
capabilities: ["get"]
cardDigest: "sha256:203f7fe48b68b32316f895038dde08afdd37efba4d86fdc14831b36b6dc19c22"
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
