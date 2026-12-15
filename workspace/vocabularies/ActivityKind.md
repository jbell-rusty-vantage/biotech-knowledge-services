---
id: "enum:ActivityKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L433-L441"]
aliases: ["activity kind"]
capabilities: ["get"]
cardDigest: "sha256:d7972663885df04eee6ae36cce565c4b3240d37575a518e418beba3b934781dd"
---
# Enum ActivityKind

Kind of process (00-DIRECTIVE section 4); finer steps go in Activity.operationKind.

Id `enum:ActivityKind` · module [K](../modules/K.md) · 7 values · used by 1 fields · raw SDL [sdl:ActivityKind](../sdl/ActivityKind.graphql)

## Values (7)

| value | description |
| --- | --- |
| `RESEARCH` |  |
| `INGESTION` |  |
| `VETTING` |  |
| `EVIDENCE_MISSION` |  |
| `VERIFICATION` |  |
| `PROJECTION` |  |
| `ANSWER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Activity](../nodes/Activity.md).`activityKind`
