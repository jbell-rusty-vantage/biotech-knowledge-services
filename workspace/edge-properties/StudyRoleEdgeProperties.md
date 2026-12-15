---
id: "edge:StudyRoleEdgeProperties"
kind: "edge-properties"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L360-L373"]
aliases: ["study role edge properties"]
capabilities: ["get"]
cardDigest: "sha256:9b4f259b5ec1e10df10789610ae33cc00ff850e0f065b465c5d2f29d58063e08"
---
# Edge properties StudyRoleEdgeProperties

HAS_STUDY_ROLE episode: AssertedEdgeProperties fields verbatim (bitemporal, one authorizing Assertion) plus the role a question filters on (Q-D3-08, Q-D3-09, D7 Q-D7-05). Valid time is read (sponsors and funders change; a registry's own record correction, e.g. ISRCTN removing Bayer as funder on 22/08/2018, is record time: it supersedes the listing Assertion and never closes a valid-time episode). The role label as printed ('Lead Sponsor', 'provided the study drug') is `Assertion.qualifiers` `roleText:<label>`, not an edge field. Every field executor-set.

| | |
| --- | --- |
| id | `edge:StudyRoleEdgeProperties` · raw SDL [sdl:StudyRoleEdgeProperties](../sdl/StudyRoleEdgeProperties.graphql) |
| module | [D3](../modules/D3.md) |
| used by relationship types | [HAS_STUDY_ROLE](../relationships/HAS_STUDY_ROLE.md) |
| set by the executor | `relationshipUid`, `assertionUid`, `validFrom`, `validTo`, `validFromPrecision`, `validToPrecision`, `validFromBasis`, `validToBasis`, `recordedFrom`, `lastWriterRunId` |

## Properties (12)

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `relationshipUid` | `String!` | yes | create+update |  | D3.graphql:L361 |
| `assertionUid` | `String!` | yes | create+update |  | D3.graphql:L362 |
| `validFrom` | `DateTime` |  | create+update |  | D3.graphql:L363 |
| `validTo` | `DateTime` |  | create+update |  | D3.graphql:L364 |
| `validFromPrecision` | [TimePrecision](../vocabularies/TimePrecision.md) |  | create+update |  | D3.graphql:L365 |
| `validToPrecision` | [TimePrecision](../vocabularies/TimePrecision.md) |  | create+update |  | D3.graphql:L366 |
| `validFromBasis` | [ValidTimeBasis](../vocabularies/ValidTimeBasis.md) | yes | create+update |  | D3.graphql:L367 |
| `validToBasis` | [ValidTimeBasis](../vocabularies/ValidTimeBasis.md) | yes | create+update |  | D3.graphql:L368 |
| `recordedFrom` | `DateTime!` | yes | create+update |  | D3.graphql:L369 |
| `recordedTo` | `DateTime` |  | create+update |  | D3.graphql:L370 |
| `lastWriterRunId` | `String` |  | create+update |  | D3.graphql:L371 |
| `roleKind` | [StudyRoleKind](../vocabularies/StudyRoleKind.md) | yes | create+update |  | D3.graphql:L372 |

## Declared on (1 fields)

- [Study](../nodes/Study.md).`roles` ([HAS_STUDY_ROLE](../relationships/HAS_STUDY_ROLE.md))

## Source definition

- `release:sdl/modules/D3.graphql#L360-L373`
