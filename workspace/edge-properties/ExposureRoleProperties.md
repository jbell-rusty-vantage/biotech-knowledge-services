---
id: "edge:ExposureRoleProperties"
kind: "edge-properties"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L197-L201"]
aliases: ["exposure role properties"]
capabilities: ["get"]
cardDigest: "sha256:aab4886cf06de663f4ab70875377d88a5bb6d946190b21ab9f114e6fcc5db718"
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
