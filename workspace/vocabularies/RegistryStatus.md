---
id: "enum:RegistryStatus"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L92-L103"]
aliases: ["registry status"]
capabilities: ["get"]
cardDigest: "sha256:c6ea7e085b07c802b48006ea6efe2e3cba4b448fce7a317a77827c7fa5005c79"
---
# Enum RegistryStatus

Recruitment status as a registry version states it (non-CTG vocabularies map here; the verbatim value is kept).

Id `enum:RegistryStatus` · module [D3](../modules/D3.md) · 10 values · used by 2 fields · raw SDL [sdl:RegistryStatus](../sdl/RegistryStatus.graphql)

## Values (10)

| value | description |
| --- | --- |
| `NOT_YET_RECRUITING` |  |
| `RECRUITING` |  |
| `ENROLLING_BY_INVITATION` |  |
| `ACTIVE_NOT_RECRUITING` |  |
| `SUSPENDED` |  |
| `TERMINATED` |  |
| `COMPLETED` |  |
| `WITHDRAWN` |  |
| `UNKNOWN` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Study](../nodes/Study.md).`overallStatus`
- [RegistrationVersion](../nodes/RegistrationVersion.md).`overallStatus`
