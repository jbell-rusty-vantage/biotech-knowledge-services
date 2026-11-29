---
id: "rel:REQUIRES_INPUT_METRIC"
kind: "relationship"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:registers/relationship-register.yaml#REQUIRES_INPUT_METRIC","release:rules/temporal-rules.yaml#REQUIRES_INPUT_METRIC","release:sdl/modules/D4.graphql#L475-L520 (AlgorithmVersion)"]
aliases: ["requires input metric"]
capabilities: ["get","neighbors","slice","find","propose:edge.structural"]
cardDigest: "sha256:802cf2a8f7e401d42ad95c63a0db26f5673995459e74c0880b160b6b230e26bb"
---
# Relationship REQUIRES_INPUT_METRIC



| | |
| --- | --- |
| id | `rel:REQUIRES_INPUT_METRIC` |
| class | **structural** — Containment, curated reference links and provenance plumbing. No Assertion is minted; evidence is optional but recorded on the plan when given. Only creatable on node types whose register executorOps allow the write. |
| module | [D4](../modules/D4.md) |
| stored direction | [AlgorithmVersion](../nodes/AlgorithmVersion.md) → [Metric](../nodes/Metric.md) (always from → to) |
| edge properties | [StructuralEdgeProperties](../edge-properties/StructuralEdgeProperties.md) |
| cardinality | many (orderIndex = source order) |
| temporal | **recorded-only** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_REQUIRES_INPUT_METRIC_writer` |
| write with | `edge.structural` |

## Stored direction and GraphQL fields

- Stored: `(:AlgorithmVersion)-[:REQUIRES_INPUT_METRIC]->(:Metric)`.
- Fields in the stored direction (OUT): `AlgorithmVersion.inputs (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (1 declared, 1 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:REQUIRES_INPUT_METRIC --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [AlgorithmVersion](../nodes/AlgorithmVersion.md) | [Metric](../nodes/Metric.md) | 1 |

## Authorization and evidence

- Structural: no Assertion authorizes it; it is created with its endpoints (`edge.structural`).

## Temporal rule

- recorded-only: edge carries recorded time only (recordedFrom/recordedTo); valid time, when needed, is read from the authorizing Assertion via r.assertionUid
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `CQ-DX-04`, `CQ-DX-07`, `Q-D4-26`
(none)

## Forbidden implications

(none)

## Tasks

(none)

## v1 navigation aliases

- `rel:REQUIRES_INPUT_METRIC` is unchanged from v1.
(none)

## Source definition

- `release:registers/relationship-register.yaml#REQUIRES_INPUT_METRIC`
- `release:rules/temporal-rules.yaml#REQUIRES_INPUT_METRIC`
- `release:sdl/modules/D4.graphql#L475-L520 (AlgorithmVersion)`
