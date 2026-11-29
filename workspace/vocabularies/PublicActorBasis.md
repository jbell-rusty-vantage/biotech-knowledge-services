---
id: "enum:PublicActorBasis"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L284-L292"]
aliases: ["public actor basis"]
capabilities: ["get"]
cardDigest: "sha256:091819234b049846c37b92ef9ae12108ccbbdbf08c789985585688d82abe91d7"
---
# Enum PublicActorBasis

Why a natural person is a public actor (the privacy gate: a Person exists only in the role that makes them public).

Id `enum:PublicActorBasis` · module [D7](../modules/D7.md) · 7 values · used by 1 fields · raw SDL [sdl:PublicActorBasis](../sdl/PublicActorBasis.graphql)

## Values (7)

| value | description |
| --- | --- |
| `OFFICER_OR_DIRECTOR` |  |
| `FOUNDER_OR_INVESTOR` |  |
| `AUTHOR_OR_INVESTIGATOR` |  |
| `SPEAKER_OR_CREATOR` |  |
| `CLINICIAN_PUBLIC_COMMENTATOR` |  |
| `ENDORSER_NAMED_BY_REGULATOR` |  |
| `OTHER_PUBLIC_ROLE` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Person](../nodes/Person.md).`publicActorBasis`
