---
id: "enum:FrontierCurationStatus"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D13.graphql#L162-L167"]
aliases: ["frontier curation status"]
capabilities: ["get"]
cardDigest: "sha256:0b142d92f96ca65e42ed285b4e9e648a5905a5c49882badd95f3e1bf8e0598a3"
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
