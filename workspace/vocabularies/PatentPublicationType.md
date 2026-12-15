---
id: "enum:PatentPublicationType"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L309-L315"]
aliases: ["patent publication type"]
capabilities: ["get"]
cardDigest: "sha256:6183d2d2151e8d95907ae9faae88eb2b19442487fe48a4152c4404898e504768"
---
# Enum PatentPublicationType

Publication type of a patent document (merges pinned PatentApplication and GrantedPatent).

Id `enum:PatentPublicationType` · module [D8](../modules/D8.md) · 5 values · used by 1 fields · raw SDL [sdl:PatentPublicationType](../sdl/PatentPublicationType.graphql)

## Values (5)

| value | description |
| --- | --- |
| `APPLICATION` |  |
| `GRANT` |  |
| `REISSUE` |  |
| `REEXAMINATION_CERTIFICATE` |  |
| `UTILITY_MODEL` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Patent](../nodes/Patent.md).`publicationType`
