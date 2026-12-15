---
id: "enum:EvidenceAuthority"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L350-L357"]
aliases: ["evidence authority"]
capabilities: ["get"]
cardDigest: "sha256:bce99f72e5f98c8fd97646107bfcc076e0f2b22490013d0a2f195a81b4700abd"
---
# Enum EvidenceAuthority

verification.v1 SourceAuthorityVector.authority, per evidence edge (is this source fit for this kind of claim).

Id `enum:EvidenceAuthority` · module [K](../modules/K.md) · 6 values · used by 1 fields · raw SDL [sdl:EvidenceAuthority](../sdl/EvidenceAuthority.graphql)

## Values (6)

| value | description |
| --- | --- |
| `PRIMARY` |  |
| `AUTHORITATIVE_AGGREGATOR` |  |
| `INDEPENDENT` |  |
| `SECONDARY` |  |
| `PROMOTIONAL` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- `EvidenceEdgeProperties`.`authority`
