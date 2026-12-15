---
id: "enum:WeightsAccess"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L302-L310"]
aliases: ["weights access"]
capabilities: ["get"]
cardDigest: "sha256:d109dd15a2497561dcb765742c839d07c436bc1dcadb101f56f9350ba176bccc"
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
