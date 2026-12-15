---
id: "enum:StudyRoleKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L334-L346"]
aliases: ["study role kind"]
capabilities: ["get"]
cardDigest: "sha256:fbd9af5fdbf5d61fc4434d7ea6fd5daed399624cdf629c9a0d8e451a04e70984"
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
