---
id: "enum:OrganizationStatus"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L171-L177"]
aliases: ["organization status"]
capabilities: ["get"]
cardDigest: "sha256:d4d29cee30a05f46ea102b6fd5b39a174fcb3612880abde1fc53019db9c35b92"
---
# Enum OrganizationStatus

Registry or self-declared status of an organization record; the dated history is in Assertions (predicate ORGANIZATION_STATUS).

Id `enum:OrganizationStatus` · module [D7](../modules/D7.md) · 5 values · used by 1 fields · raw SDL [sdl:OrganizationStatus](../sdl/OrganizationStatus.graphql)

## Values (5)

| value | description |
| --- | --- |
| `ACTIVE` |  |
| `INACTIVE` |  |
| `DISSOLVED` |  |
| `MERGED_OR_ACQUIRED` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Organization](../nodes/Organization.md).`status`
