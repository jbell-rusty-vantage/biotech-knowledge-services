---
id: "edge:EventRoleEdgeProperties"
kind: "edge-properties"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D13.graphql#L184-L191"]
aliases: ["event role edge properties"]
capabilities: ["get"]
cardDigest: "sha256:6245152d8e925811b53587ee61a32f1cf4adde36f8ef82f2b2195c6754396bfd"
---
# Edge properties EventRoleEdgeProperties

Asserted recorded-time episode for INVOLVES (Event → Organization | Person). Domain-local superset of the kernel base type AssertedRecordedProperties (kernel rule M11): its five fields verbatim and in order (same names, types, nullability; executor-set from the one authorizing Assertion, predicate INVOLVES), then the qualifiers investor questions filter on: the event role only (Q-D13-03 sponsors and applicants, Q-D13-06 investors, lenders and issuers, Q-D13-14 regulators and sponsors, Q-D13-33 sponsors). No valid-time fields: an involvement has no validity of its own beyond the event's clocks (09-reasoning.md, bitemporal table); any time the source states stays on the authorizing Assertion. Class asserted (the base type's class). `role` is copied from the authorizing Assertion's qualifier `role=<EventRole>`; what the source printed ("lead investor", "sole book-running manager") stays on that Assertion as the qualifier `roleText:<label>` (kernel rule M11(3): a field that only reproduces the source's wording is not an edge field).

| | |
| --- | --- |
| id | `edge:EventRoleEdgeProperties` · raw SDL [sdl:EventRoleEdgeProperties](../sdl/EventRoleEdgeProperties.graphql) |
| module | [D13](../modules/D13.md) |
| used by relationship types | [INVOLVES](../relationships/INVOLVES.md) |
| set by the executor | `relationshipUid`, `assertionUid`, `recordedFrom`, `lastWriterRunId` |

## Properties (6)

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `relationshipUid` | `String!` | yes | create+update |  | D13.graphql:L185 |
| `assertionUid` | `String!` | yes | create+update |  | D13.graphql:L186 |
| `recordedFrom` | `DateTime!` | yes | create+update |  | D13.graphql:L187 |
| `recordedTo` | `DateTime` |  | create+update |  | D13.graphql:L188 |
| `lastWriterRunId` | `String` |  | create+update |  | D13.graphql:L189 |
| `role` | [EventRole](../vocabularies/EventRole.md) | yes | create+update |  | D13.graphql:L190 |

## Declared on (2 fields)

- [Event](../nodes/Event.md).`involvedOrganizations` ([INVOLVES](../relationships/INVOLVES.md))
- [Event](../nodes/Event.md).`involvedPeople` ([INVOLVES](../relationships/INVOLVES.md))

## Source definition

- `release:sdl/modules/D13.graphql#L184-L191`
