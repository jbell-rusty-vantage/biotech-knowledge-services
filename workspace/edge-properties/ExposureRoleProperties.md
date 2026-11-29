---
id: "edge:ExposureRoleProperties"
kind: "edge-properties"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L197-L201"]
aliases: ["exposure role properties"]
capabilities: ["get"]
cardDigest: "sha256:1206db9db47c50d807991902b7499807defb756e9a30114e60e7ba18c6433370"
---
# Edge properties ExposureRoleProperties

Structural exposure attachment (EXPOSED_TO), recorded time only. Kernel StructuralEdgeProperties fields first, then the exposure role. Questions: CQ-MX-02, CQ-MX-04, Q-D2-09.

| | |
| --- | --- |
| id | `edge:ExposureRoleProperties` · raw SDL [sdl:ExposureRoleProperties](../sdl/ExposureRoleProperties.graphql) |
| module | [D2](../modules/D2.md) |
| used by relationship types | [EXPOSED_TO](../relationships/EXPOSED_TO.md) |
| set by the executor | `lastWriterRunId` |

## Properties (3)

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `orderIndex` | `Int` |  | create+update |  | D2.graphql:L198 |
| `lastWriterRunId` | `String` |  | create+update |  | D2.graphql:L199 |
| `exposureRole` | [ExposureRole](../vocabularies/ExposureRole.md) | yes | create+update |  | D2.graphql:L200 |

## Declared on (1 fields)

- [MechanismEvidenceContext](../nodes/MechanismEvidenceContext.md).`exposures` ([EXPOSED_TO](../relationships/EXPOSED_TO.md))

## Source definition

- `release:sdl/modules/D2.graphql#L197-L201`
