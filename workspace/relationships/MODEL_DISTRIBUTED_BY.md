---
id: "rel:MODEL_DISTRIBUTED_BY"
kind: "relationship"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:registers/relationship-register.yaml#MODEL_DISTRIBUTED_BY","release:rules/temporal-rules.yaml#MODEL_DISTRIBUTED_BY","release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)"]
aliases: ["model distributed by"]
capabilities: ["get","neighbors","slice","find","propose:edge.assert"]
cardDigest: "sha256:26492eb4d861dd9936c8a36a6296616c3ae83739af6c3e548e50ed978e157c96"
---
# Relationship MODEL_DISTRIBUTED_BY



| | |
| --- | --- |
| id | `rel:MODEL_DISTRIBUTED_BY` |
| class | **asserted** — One Assertion per episode (assertionKind RELATIONSHIP, predicate = the edge type, ASSERTED_BY, HAS_SUBJECT, HAS_OBJECT). The edge carries relationshipUid, assertionUid and recordedFrom; episode types (AssertedEdgeProperties and module episode profiles) also carry the validity copied from the Assertion. At least one HAS_EVIDENCE {role: SUPPORTS} to a SourceLocator. Exclusive types reject an overlapping episode of the same asserter only. |
| module | [D14](../modules/D14.md) |
| stored direction | [ModelVersion](../nodes/ModelVersion.md) → [Organization](../nodes/Organization.md) (always from → to) |
| edge properties | [AssertedEdgeProperties](../edge-properties/AssertedEdgeProperties.md) |
| cardinality | many |
| temporal | **episode** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_MODEL_DISTRIBUTED_BY_assertion`, `rel_MODEL_DISTRIBUTED_BY_uid`, `rel_MODEL_DISTRIBUTED_BY_writer` |
| write with | `edge.assert` |

## Stored direction and GraphQL fields

- Stored: `(:ModelVersion)-[:MODEL_DISTRIBUTED_BY]->(:Organization)`.
- Fields in the stored direction (OUT): `ModelVersion.distributors (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (1 declared, 1 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:MODEL_DISTRIBUTED_BY --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [ModelVersion](../nodes/ModelVersion.md) | [Organization](../nodes/Organization.md) | 1 |

## Authorization and evidence

- Each stored edge is authorized by exactly one Assertion (`r.assertionUid`) with predicate [MODEL_DISTRIBUTED_BY](../predicates/MODEL_DISTRIBUTED_BY.md) (authorizing); the Assertion cites its evidence: `(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.

## Temporal rule

- episode: edge carries valid time (validFrom/validTo with basis/precision) and recorded time
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `Q-D14-06`, `Q-D14-11`
(none)

## Forbidden implications

- `HOLDS_STAKE` does NOT imply `MODEL_DISTRIBUTED_BY`

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:registers/relationship-register.yaml#MODEL_DISTRIBUTED_BY`
- `release:rules/temporal-rules.yaml#MODEL_DISTRIBUTED_BY`
- `release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)`
