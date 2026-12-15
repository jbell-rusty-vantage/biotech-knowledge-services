---
id: "enum:RegistryStatus"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L92-L103"]
aliases: ["registry status"]
capabilities: ["get"]
cardDigest: "sha256:95542184857a76eebff292e0ab3eb38e56515d1f37dbac18d4e0c8d3ea61ad29"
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
