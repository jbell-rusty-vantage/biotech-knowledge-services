---
id: "enum:PatentDateBasis"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L318-L324"]
aliases: ["patent date basis"]
capabilities: ["get"]
cardDigest: "sha256:d6159556998ac411a22ac30070e1a5a6f41fab7161fa1263807649eb160810bf"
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
