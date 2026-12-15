---
id: "rel:EVALUATES_ON"
kind: "relationship"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:registers/relationship-register.yaml#EVALUATES_ON","release:rules/temporal-rules.yaml#EVALUATES_ON","release:sdl/modules/D14.graphql#L158-L188 (BenchmarkVersion)"]
aliases: ["evaluates on"]
capabilities: ["get","neighbors","slice","find","propose:edge.structural"]
cardDigest: "sha256:881f334d2092fd9e82632950bd6aa007de0647303435a7c0f56bc28c450b71a5"
---
# Relationship EVALUATES_ON



| | |
| --- | --- |
| id | `rel:EVALUATES_ON` |
| class | **structural** — Containment, curated reference links and provenance plumbing. No Assertion is minted; evidence is optional but recorded on the plan when given. Only creatable on node types whose register executorOps allow the write. |
| module | [D14](../modules/D14.md) |
| stored direction | [BenchmarkVersion](../nodes/BenchmarkVersion.md) → [DataAssetVersion](../nodes/DataAssetVersion.md) (always from → to) |
| edge properties | [StructuralEdgeProperties](../edge-properties/StructuralEdgeProperties.md) |
| cardinality | many |
| temporal | **recorded-only** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_EVALUATES_ON_writer` |
| write with | `edge.structural` |

## Stored direction and GraphQL fields

- Stored: `(:BenchmarkVersion)-[:EVALUATES_ON]->(:DataAssetVersion)`.
- Fields in the stored direction (OUT): `BenchmarkVersion.evaluatesOn (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (1 declared, 1 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:EVALUATES_ON --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [BenchmarkVersion](../nodes/BenchmarkVersion.md) | [DataAssetVersion](../nodes/DataAssetVersion.md) | 1 |

## Authorization and evidence

- Structural: no Assertion authorizes it; it is created with its endpoints (`edge.structural`).

## Temporal rule

- recorded-only: edge carries recorded time only (recordedFrom/recordedTo); valid time, when needed, is read from the authorizing Assertion via r.assertionUid
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `Q-D14-04`
(none)

## Forbidden implications

(none)

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:registers/relationship-register.yaml#EVALUATES_ON`
- `release:rules/temporal-rules.yaml#EVALUATES_ON`
- `release:sdl/modules/D14.graphql#L158-L188 (BenchmarkVersion)`
