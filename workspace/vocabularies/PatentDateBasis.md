---
id: "enum:PatentDateBasis"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L318-L324"]
aliases: ["patent date basis"]
capabilities: ["get"]
cardDigest: "sha256:38a370784f636767efe120e4176242425081f2ac570c1a71b9a5276f78cc5fc5"
---
# Enum PatentDateBasis

Where a patent date (expiry) comes from: the office, an aggregator's estimate (Google Patents says its status 'is an assumption'), a company filing, a court.

Id `enum:PatentDateBasis` · module [D8](../modules/D8.md) · 5 values · used by 1 fields · raw SDL [sdl:PatentDateBasis](../sdl/PatentDateBasis.graphql)

## Values (5)

| value | description |
| --- | --- |
| `OFFICE_RECORD` |  |
| `AGGREGATOR_ESTIMATE` |  |
| `COMPANY_DISCLOSURE` |  |
| `COURT_RECORD` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Patent](../nodes/Patent.md).`expiryBasis`
