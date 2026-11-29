---
id: "enum:WeightsAccess"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L302-L310"]
aliases: ["weights access"]
capabilities: ["get"]
cardDigest: "sha256:c5e2c415e5dda314241a5c9b63529819a2c8d0b803ac3e11c416503fbd6452fc"
---
# Enum WeightsAccess

How the weights of a ModelVersion can be obtained (latest observed; history is TERMS_STATED).

Id `enum:WeightsAccess` · module [D14](../modules/D14.md) · 7 values · used by 1 fields · raw SDL [sdl:WeightsAccess](../sdl/WeightsAccess.graphql)

## Values (7)

| value | description |
| --- | --- |
| `OPEN_DOWNLOAD` |  |
| `GATED_DOWNLOAD` |  |
| `HOSTED_SERVICE_ONLY` |  |
| `API_ONLY` |  |
| `PARTNER_ONLY` |  |
| `INTERNAL_ONLY` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ModelVersion](../nodes/ModelVersion.md).`weightsAccess`
