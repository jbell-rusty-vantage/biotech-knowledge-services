---
id: "enum:PatentPublicationType"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L309-L315"]
aliases: ["patent publication type"]
capabilities: ["get"]
cardDigest: "sha256:86868e977e3b46404e1b40e1a2e18cd74274687cd738b9347384ee812e6e0995"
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
