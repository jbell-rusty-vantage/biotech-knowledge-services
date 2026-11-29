---
id: "enum:FrontierCurationStatus"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D13.graphql#L162-L167"]
aliases: ["frontier curation status"]
capabilities: ["get"]
cardDigest: "sha256:98bff7a3ef8462da0f60c3b9c2ff1524c8d2eb6eda003bf8791cc0a11c291bb8"
---
# Enum FrontierCurationStatus

Curation status of a frontier, set only by a vocabulary version bump with a rationale; never a judgment of success. MATURED is a vocabulary-retirement state (the frontier stops admitting new milestone attachments) whose bump rationale must cite an accepted BREAKTHROUGH_JUDGMENT Assessment about the Frontier; it is never set by a progress computation (vocab-frontiers.yaml 0.2.1).

Id `enum:FrontierCurationStatus` · module [D13](../modules/D13.md) · 4 values · used by 1 fields · raw SDL [sdl:FrontierCurationStatus](../sdl/FrontierCurationStatus.graphql)

## Values (4)

| value | description |
| --- | --- |
| `ACTIVE` |  |
| `DORMANT` |  |
| `MATURED` |  |
| `DEPRECATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Frontier](../nodes/Frontier.md).`curationStatus`
