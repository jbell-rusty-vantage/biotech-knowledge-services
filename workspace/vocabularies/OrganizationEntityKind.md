---
id: "enum:OrganizationEntityKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L135-L145"]
aliases: ["organization entity kind"]
capabilities: ["get"]
cardDigest: "sha256:42deb4661b9a99849a08137cafd772fe04eef20258dc323212d4d020738ef861"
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
