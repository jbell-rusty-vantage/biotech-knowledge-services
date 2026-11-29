---
id: "rel:DATA_PROVIDED_BY"
kind: "relationship"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:registers/relationship-register.yaml#DATA_PROVIDED_BY","release:rules/temporal-rules.yaml#DATA_PROVIDED_BY","release:sdl/modules/D14.graphql#L117-L147 (DataAssetVersion)"]
aliases: ["data provided by"]
capabilities: ["get","neighbors","slice","find","propose:edge.assert"]
cardDigest: "sha256:818d15b01337eab4a28b065e392a4a78f74e26ea3df4619253b37066c388b32c"
---
# Relationship DATA_PROVIDED_BY



| | |
| --- | --- |
| id | `rel:DATA_PROVIDED_BY` |
| class | **asserted** — One Assertion per episode (assertionKind RELATIONSHIP, predicate = the edge type, ASSERTED_BY, HAS_SUBJECT, HAS_OBJECT). The edge carries relationshipUid, assertionUid and recordedFrom; episode types (AssertedEdgeProperties and module episode profiles) also carry the validity copied from the Assertion. At least one HAS_EVIDENCE {role: SUPPORTS} to a SourceLocator. Exclusive types reject an overlapping episode of the same asserter only. |
| module | [D14](../modules/D14.md) |
| stored direction | [DataAssetVersion](../nodes/DataAssetVersion.md) → [Organization](../nodes/Organization.md) (always from → to) |
| edge properties | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) |
| cardinality | many |
| temporal | **recorded-only** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_DATA_PROVIDED_BY_assertion`, `rel_DATA_PROVIDED_BY_uid`, `rel_DATA_PROVIDED_BY_writer` |
| write with | `edge.assert` |

## Stored direction and GraphQL fields

- Stored: `(:DataAssetVersion)-[:DATA_PROVIDED_BY]->(:Organization)`.
- Fields in the stored direction (OUT): `DataAssetVersion.providers (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (1 declared, 1 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:DATA_PROVIDED_BY --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [DataAssetVersion](../nodes/DataAssetVersion.md) | [Organization](../nodes/Organization.md) | 1 |

## Authorization and evidence

- Each stored edge is authorized by exactly one Assertion (`r.assertionUid`) with predicate [DATA_PROVIDED_BY](../predicates/DATA_PROVIDED_BY.md) (authorizing); the Assertion cites its evidence: `(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.

## Temporal rule

- recorded-only: edge carries recorded time only (recordedFrom/recordedTo); valid time, when needed, is read from the authorizing Assertion via r.assertionUid
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `Q-D14-05`, `Q-D14-06`
(none)

## Forbidden implications

- `DATA_PROVIDED_BY` does NOT imply `DEVELOPED_BY`

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:registers/relationship-register.yaml#DATA_PROVIDED_BY`
- `release:rules/temporal-rules.yaml#DATA_PROVIDED_BY`
- `release:sdl/modules/D14.graphql#L117-L147 (DataAssetVersion)`
