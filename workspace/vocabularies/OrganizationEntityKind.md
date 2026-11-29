---
id: "enum:OrganizationEntityKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L135-L145"]
aliases: ["organization entity kind"]
capabilities: ["get"]
cardDigest: "sha256:3dab954cf4a362d529a1ed01390527c3e259c6d9309042f8ac7047a6ba9d86e1"
---
# Enum OrganizationEntityKind

What kind of organizational record this is. Replaces the pinned LegalEntity type (LEGAL_ENTITY) and the CORPORATE_GROUP / fund-vehicle distinctions the ownership questions need.

Id `enum:OrganizationEntityKind` · module [D7](../modules/D7.md) · 5 values · used by 1 fields · raw SDL [sdl:OrganizationEntityKind](../sdl/OrganizationEntityKind.graphql)

## Values (5)

| value | description |
| --- | --- |
| `LEGAL_ENTITY` | One legal person registered in a jurisdiction (corporation, LLC, limited company, P.A., trust, fund LP). |
| `CORPORATE_GROUP` | A group named collectively by a source ('EdenRoc Sciences companies', 'Entities affiliated with Andreessen Horowitz'); never pushed to its members. |
| `DIVISION_OR_UNIT` | A business unit, lab, division or programme office without separate legal personality. |
| `PUBLIC_BODY` | A government or intergovernmental body (regulator, funder agency). |
| `UNSPECIFIED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Organization](../nodes/Organization.md).`entityKind`
