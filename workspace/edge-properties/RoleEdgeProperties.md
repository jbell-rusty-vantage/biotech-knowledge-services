---
id: "edge:RoleEdgeProperties"
kind: "edge-properties"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L44-L57"]
aliases: ["role edge properties"]
capabilities: ["get"]
cardDigest: "sha256:b321c8d71b9ddf31289075b649145f2de832fffbf4b35f982718a17ed601e8e1"
---
# Edge properties RoleEdgeProperties

HOLDS_ROLE episode: AssertedEdgeProperties plus the role qualifier. `roleKind` is the normalized role; the title or code exactly as printed ("B", "Director", "paid advisor", "Chief Executive Officer") is the authorizing Assertion's qualifier `roleText:` (R-30: a field that only reproduces the source's wording stays on the Assertion). When no bound is stated, the bounds stay null (basis OBSERVATION_ONLY / PUBLICATION_PROXY) and the date at which the source states the role held (table as-of date, filing signature date, revision date of a present-tense statement) is the authorizing Assertion's `validObservedAt`, read through `assertionUid`.

| | |
| --- | --- |
| id | `edge:RoleEdgeProperties` · raw SDL [sdl:RoleEdgeProperties](../sdl/RoleEdgeProperties.graphql) |
| module | [D7](../modules/D7.md) |
| used by relationship types | [HOLDS_ROLE](../relationships/HOLDS_ROLE.md) |
| set by the executor | `relationshipUid`, `assertionUid`, `validFrom`, `validTo`, `validFromPrecision`, `validToPrecision`, `validFromBasis`, `validToBasis`, `recordedFrom`, `lastWriterRunId` |

## Properties (12)

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `relationshipUid` | `String!` | yes | create+update |  | D7.graphql:L45 |
| `assertionUid` | `String!` | yes | create+update |  | D7.graphql:L46 |
| `validFrom` | `DateTime` |  | create+update |  | D7.graphql:L47 |
| `validTo` | `DateTime` |  | create+update |  | D7.graphql:L48 |
| `validFromPrecision` | [TimePrecision](../vocabularies/TimePrecision.md) |  | create+update |  | D7.graphql:L49 |
| `validToPrecision` | [TimePrecision](../vocabularies/TimePrecision.md) |  | create+update |  | D7.graphql:L50 |
| `validFromBasis` | [ValidTimeBasis](../vocabularies/ValidTimeBasis.md) | yes | create+update |  | D7.graphql:L51 |
| `validToBasis` | [ValidTimeBasis](../vocabularies/ValidTimeBasis.md) | yes | create+update |  | D7.graphql:L52 |
| `recordedFrom` | `DateTime!` | yes | create+update |  | D7.graphql:L53 |
| `recordedTo` | `DateTime` |  | create+update |  | D7.graphql:L54 |
| `lastWriterRunId` | `String` |  | create+update |  | D7.graphql:L55 |
| `roleKind` | [OrgRoleKind](../vocabularies/OrgRoleKind.md) | yes | create+update |  | D7.graphql:L56 |

## Declared on (1 fields)

- [Person](../nodes/Person.md).`holdsRoles` ([HOLDS_ROLE](../relationships/HOLDS_ROLE.md))

## Source definition

- `release:sdl/modules/D7.graphql#L44-L57`
