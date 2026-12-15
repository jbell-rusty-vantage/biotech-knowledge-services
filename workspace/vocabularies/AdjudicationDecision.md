---
id: "enum:AdjudicationDecision"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L329-L333"]
aliases: ["adjudication decision"]
capabilities: ["get"]
cardDigest: "sha256:fba31772630651cc39d4fdd281055b8a09537823adbe4f107511d562b3ce84ec"
---
# Enum AdjudicationDecision

verification.v1 adjudication decision (human review of a held result).

Id `enum:AdjudicationDecision` · module [K](../modules/K.md) · 3 values · used by 1 fields · raw SDL [sdl:AdjudicationDecision](../sdl/AdjudicationDecision.graphql)

## Values (3)

| value | description |
| --- | --- |
| `AFFIRM` |  |
| `REJECT` |  |
| `DEFER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Adjudication](../nodes/Adjudication.md).`decision`
