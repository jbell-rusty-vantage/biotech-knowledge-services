---
id: "enum:StudyRoleKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L328-L340"]
aliases: ["study role kind"]
capabilities: ["get"]
cardDigest: "sha256:5ad9f157db4e9180a7a9e292cca0f877e93b4e029c2c06311e4167c071e3da58"
---
# Enum StudyRoleKind

Role a party holds toward a study as one source states it (CTG sponsor/collaborators/responsible party, ISRCTN sponsor/funders, paper funding and acknowledgement sections). FUNDING_AWARD points at a D7 Award.

Id `enum:StudyRoleKind` · module [D3](../modules/D3.md) · 11 values · used by 1 fields · raw SDL [sdl:StudyRoleKind](../sdl/StudyRoleKind.graphql)

## Values (11)

| value | description |
| --- | --- |
| `LEAD_SPONSOR` |  |
| `SPONSOR` |  |
| `COLLABORATOR` |  |
| `FUNDER` |  |
| `FUNDING_AWARD` |  |
| `MATERIAL_PROVIDER` |  |
| `CRO` |  |
| `SITE` |  |
| `PRINCIPAL_INVESTIGATOR` |  |
| `RESPONSIBLE_PARTY` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- `StudyRoleEdgeProperties`.`roleKind`
