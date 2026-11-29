---
id: "enum:AdjudicationDecision"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L329-L333"]
aliases: ["adjudication decision"]
capabilities: ["get"]
cardDigest: "sha256:d0f3a5b519909066bd3ef20284d2bb33e52a3205d08a1f4b55e35cc5ae93baec"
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
