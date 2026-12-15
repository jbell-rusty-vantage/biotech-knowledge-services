---
id: "rel:RESULT_FOR"
kind: "relationship"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:registers/relationship-register.yaml#RESULT_FOR","release:rules/temporal-rules.yaml#RESULT_FOR","release:sdl/modules/D3.graphql#L758-L817 (StudyResult)"]
aliases: ["result for"]
capabilities: ["get","neighbors","slice","find","propose:edge.structural","pattern"]
cardDigest: "sha256:ac930c89b5ae5d41ab816a92fe221097a634e223b4a11331eb078b9c3aa0159a"
---
# Relationship RESULT_FOR



| | |
| --- | --- |
| id | `rel:RESULT_FOR` |
| class | **structural** — Containment, curated reference links and provenance plumbing. No Assertion is minted; evidence is optional but recorded on the plan when given. Only creatable on node types whose register executorOps allow the write. |
| module | [D3](../modules/D3.md) |
| stored direction | [StudyResult](../nodes/StudyResult.md) → [OutcomeDefinition](../nodes/OutcomeDefinition.md) (always from → to) |
| edge properties | [StructuralEdgeProperties](../edge-properties/StructuralEdgeProperties.md) |
| cardinality | exactly_one |
| temporal | **recorded-only** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_RESULT_FOR_writer` |
| write with | `edge.structural` |

## Stored direction and GraphQL fields

- Stored: `(:StudyResult)-[:RESULT_FOR]->(:OutcomeDefinition)`.
- Fields in the stored direction (OUT): `StudyResult.outcome (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (1 declared, 1 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:RESULT_FOR --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [StudyResult](../nodes/StudyResult.md) | [OutcomeDefinition](../nodes/OutcomeDefinition.md) | 1 |

## Authorization and evidence

- Structural: no Assertion authorizes it; it is created with its endpoints (`edge.structural`).

## Temporal rule

- recorded-only: edge carries recorded time only (recordedFrom/recordedTo); valid time, when needed, is read from the authorizing Assertion via r.assertionUid
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `CQ-ST-05`, `CQ-ST-06`, `Q-D3-04`, `Q-D3-05`
- [D3/Q-D3-04](../patterns/D3/Q-D3-04.md) (supported)
- [QP/P-06b](../patterns/QP/P-06b.md) (supported)

## Forbidden implications

(none)

## Tasks

- [Ingest a study with its registration versions, intervention material and results](../tasks/ingest-study-publication.md)

## v1 navigation aliases

- `rel:RESULT_FOR` is unchanged from v1.
(none)

## Source definition

- `release:registers/relationship-register.yaml#RESULT_FOR`
- `release:rules/temporal-rules.yaml#RESULT_FOR`
- `release:sdl/modules/D3.graphql#L758-L817 (StudyResult)`
