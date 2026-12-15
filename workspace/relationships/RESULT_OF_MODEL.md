---
id: "rel:RESULT_OF_MODEL"
kind: "relationship"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:registers/relationship-register.yaml#RESULT_OF_MODEL","release:rules/temporal-rules.yaml#RESULT_OF_MODEL","release:sdl/modules/D14.graphql#L199-L231 (EvaluationResult)"]
aliases: ["result of model"]
capabilities: ["get","neighbors","slice","find","propose:edge.assert"]
cardDigest: "sha256:96d18ace9ee11a4bec8b9d9b4d2c9e5b041747b73ce67d58af2b962b9015b8a0"
---
# Relationship RESULT_OF_MODEL



| | |
| --- | --- |
| id | `rel:RESULT_OF_MODEL` |
| class | **asserted** — One Assertion per episode (assertionKind RELATIONSHIP, predicate = the edge type, ASSERTED_BY, HAS_SUBJECT, HAS_OBJECT). The edge carries relationshipUid, assertionUid and recordedFrom; episode types (AssertedEdgeProperties and module episode profiles) also carry the validity copied from the Assertion. At least one HAS_EVIDENCE {role: SUPPORTS} to a SourceLocator. Exclusive types reject an overlapping episode of the same asserter only. |
| module | [D14](../modules/D14.md) |
| stored direction | [EvaluationResult](../nodes/EvaluationResult.md) → [ModelVersion](../nodes/ModelVersion.md) (always from → to) |
| edge properties | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) |
| cardinality | exactly_one |
| temporal | **recorded-only** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_RESULT_OF_MODEL_assertion`, `rel_RESULT_OF_MODEL_uid`, `rel_RESULT_OF_MODEL_writer` |
| write with | `edge.assert` |

## Stored direction and GraphQL fields

- Stored: `(:EvaluationResult)-[:RESULT_OF_MODEL]->(:ModelVersion)`.
- Fields in the stored direction (OUT): `EvaluationResult.model (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (1 declared, 1 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:RESULT_OF_MODEL --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [EvaluationResult](../nodes/EvaluationResult.md) | [ModelVersion](../nodes/ModelVersion.md) | 1 |

## Authorization and evidence

- Each stored edge is authorized by exactly one Assertion (`r.assertionUid`) with predicate [RESULT_OF_MODEL](../predicates/RESULT_OF_MODEL.md) (authorizing); the Assertion cites its evidence: `(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.

## Temporal rule

- recorded-only: edge carries recorded time only (recordedFrom/recordedTo); valid time, when needed, is read from the authorizing Assertion via r.assertionUid
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `Q-D14-04`
(none)

## Forbidden implications

- `RESULT_OF_MODEL` does NOT imply `HIT_RATE_CLAIMED`

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:registers/relationship-register.yaml#RESULT_OF_MODEL`
- `release:rules/temporal-rules.yaml#RESULT_OF_MODEL`
- `release:sdl/modules/D14.graphql#L199-L231 (EvaluationResult)`
