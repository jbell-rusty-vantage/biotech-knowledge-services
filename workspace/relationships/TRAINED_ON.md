---
id: "rel:TRAINED_ON"
kind: "relationship"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:registers/relationship-register.yaml#TRAINED_ON","release:rules/temporal-rules.yaml#TRAINED_ON","release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)"]
aliases: ["trained on"]
capabilities: ["get","neighbors","slice","find","propose:edge.assert"]
cardDigest: "sha256:8d71613ef85e1f509ef3e3e766183d31962516fab5802f94a96035cd4a2df096"
---
# Relationship TRAINED_ON



| | |
| --- | --- |
| id | `rel:TRAINED_ON` |
| class | **asserted** — One Assertion per episode (assertionKind RELATIONSHIP, predicate = the edge type, ASSERTED_BY, HAS_SUBJECT, HAS_OBJECT). The edge carries relationshipUid, assertionUid and recordedFrom; episode types (AssertedEdgeProperties and module episode profiles) also carry the validity copied from the Assertion. At least one HAS_EVIDENCE {role: SUPPORTS} to a SourceLocator. Exclusive types reject an overlapping episode of the same asserter only. |
| module | [D14](../modules/D14.md) |
| stored direction | [ModelVersion](../nodes/ModelVersion.md) → [DataAssetVersion](../nodes/DataAssetVersion.md) (always from → to) |
| edge properties | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) |
| cardinality | many |
| temporal | **recorded-only** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_TRAINED_ON_assertion`, `rel_TRAINED_ON_uid`, `rel_TRAINED_ON_writer` |
| write with | `edge.assert` |

## Stored direction and GraphQL fields

- Stored: `(:ModelVersion)-[:TRAINED_ON]->(:DataAssetVersion)`.
- Fields in the stored direction (OUT): `ModelVersion.trainedOn (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (1 declared, 1 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:TRAINED_ON --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [ModelVersion](../nodes/ModelVersion.md) | [DataAssetVersion](../nodes/DataAssetVersion.md) | 1 |

## Authorization and evidence

- Each stored edge is authorized by exactly one Assertion (`r.assertionUid`) with predicate [TRAINED_ON](../predicates/TRAINED_ON.md) (authorizing); the Assertion cites its evidence: `(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.

## Temporal rule

- recorded-only: edge carries recorded time only (recordedFrom/recordedTo); valid time, when needed, is read from the authorizing Assertion via r.assertionUid
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `Q-D14-03`, `Q-D14-05`
(none)

## Forbidden implications

- `TRAINED_ON` does NOT imply `TERMS_STATED`

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:registers/relationship-register.yaml#TRAINED_ON`
- `release:rules/temporal-rules.yaml#TRAINED_ON`
- `release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)`
