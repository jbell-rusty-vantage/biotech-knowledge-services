---
id: "enum:OrganizationStatus"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L171-L177"]
aliases: ["organization status"]
capabilities: ["get"]
cardDigest: "sha256:51ac6cfcc3453ca90849bec99dd809c6a5cb1e3bfc6883a2e64e56e81848c493"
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
