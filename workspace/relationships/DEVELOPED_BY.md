---
id: "rel:DEVELOPED_BY"
kind: "relationship"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:registers/relationship-register.yaml#DEVELOPED_BY","release:rules/temporal-rules.yaml#DEVELOPED_BY","release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)"]
aliases: ["developed by"]
capabilities: ["get","neighbors","slice","find","propose:edge.assert"]
cardDigest: "sha256:20271a8b888e3d9fa406c53ee85f808d31151788f08fb3c94b04a236854a6af9"
---
# Relationship DEVELOPED_BY



| | |
| --- | --- |
| id | `rel:DEVELOPED_BY` |
| class | **asserted** — One Assertion per episode (assertionKind RELATIONSHIP, predicate = the edge type, ASSERTED_BY, HAS_SUBJECT, HAS_OBJECT). The edge carries relationshipUid, assertionUid and recordedFrom; episode types (AssertedEdgeProperties and module episode profiles) also carry the validity copied from the Assertion. At least one HAS_EVIDENCE {role: SUPPORTS} to a SourceLocator. Exclusive types reject an overlapping episode of the same asserter only. |
| module | [D14](../modules/D14.md) |
| stored direction | [ModelVersion](../nodes/ModelVersion.md) → [Organization](../nodes/Organization.md) \| [Person](../nodes/Person.md) (always from → to) |
| edge properties | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) |
| cardinality | many |
| temporal | **recorded-only** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_DEVELOPED_BY_assertion`, `rel_DEVELOPED_BY_uid`, `rel_DEVELOPED_BY_writer` |
| write with | `edge.assert` |

## Stored direction and GraphQL fields

- Stored: `(:ModelVersion)-[:DEVELOPED_BY]->(:Organization)` (other declared endpoints below).
- Fields in the stored direction (OUT): `ModelVersion.developerOrganizations (OUT)`, `ModelVersion.developerPeople (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (2 declared, 2 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:DEVELOPED_BY --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [ModelVersion](../nodes/ModelVersion.md) | [Organization](../nodes/Organization.md) | 1 |
| [ModelVersion](../nodes/ModelVersion.md) | [Person](../nodes/Person.md) | 1 |

## Authorization and evidence

- Each stored edge is authorized by exactly one Assertion (`r.assertionUid`) with predicate [DEVELOPED_BY](../predicates/DEVELOPED_BY.md) (authorizing); the Assertion cites its evidence: `(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.

## Temporal rule

- recorded-only: edge carries recorded time only (recordedFrom/recordedTo); valid time, when needed, is read from the authorizing Assertion via r.assertionUid
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `Q-D14-01`, `Q-D14-03`, `Q-D14-06`
(none)

## Forbidden implications

- `HOLDS_STAKE` does NOT imply `DEVELOPED_BY`
- `DATA_PROVIDED_BY` does NOT imply `DEVELOPED_BY`

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:registers/relationship-register.yaml#DEVELOPED_BY`
- `release:rules/temporal-rules.yaml#DEVELOPED_BY`
- `release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)`
