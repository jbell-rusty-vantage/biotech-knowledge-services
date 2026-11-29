---
id: "enum:ActivityKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L433-L441"]
aliases: ["activity kind"]
capabilities: ["get"]
cardDigest: "sha256:22ef9140fb1cca1a610013c9be180f774f61208ba1013daea84250323b43a4cf"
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
