---
id: "enum:RequirementBasis"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L101-L105"]
aliases: ["requirement basis"]
capabilities: ["get"]
cardDigest: "sha256:371d36226d57e8fa733cd872da7cdf34bf5b0d476701a93984c3b1908f56f362"
---
# Enum RequirementBasis

Pinned RequirementBasis (kept): who decided the requirement level.

Id `enum:RequirementBasis` · module [D5](../modules/D5.md) · 3 values · used by 1 fields · raw SDL [sdl:RequirementBasis](../sdl/RequirementBasis.graphql)

## Values (3)

| value | description |
| --- | --- |
| `STATED_BY_SOURCE` |  |
| `EDITORIAL_INFERENCE` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolStep](../nodes/ProtocolStep.md).`requirementBasis`
