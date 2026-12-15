---
id: "enum:PublicActorBasis"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L284-L292"]
aliases: ["public actor basis"]
capabilities: ["get"]
cardDigest: "sha256:97a32b513145de820bd38f30017e475d1584be4213e8bc424ef3950d94a85bd4"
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
