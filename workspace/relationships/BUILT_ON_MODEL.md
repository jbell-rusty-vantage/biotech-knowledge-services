---
id: "rel:BUILT_ON_MODEL"
kind: "relationship"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:registers/relationship-register.yaml#BUILT_ON_MODEL","release:rules/temporal-rules.yaml#BUILT_ON_MODEL","release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)"]
aliases: ["built on model"]
capabilities: ["get","neighbors","slice","find","propose:edge.assert"]
cardDigest: "sha256:e4d9726409935802a4a537a3b61a1c20e4d786bbf6ea3ade863ff4076feca9ff"
---
# Relationship BUILT_ON_MODEL



| | |
| --- | --- |
| id | `rel:BUILT_ON_MODEL` |
| class | **asserted** — One Assertion per episode (assertionKind RELATIONSHIP, predicate = the edge type, ASSERTED_BY, HAS_SUBJECT, HAS_OBJECT). The edge carries relationshipUid, assertionUid and recordedFrom; episode types (AssertedEdgeProperties and module episode profiles) also carry the validity copied from the Assertion. At least one HAS_EVIDENCE {role: SUPPORTS} to a SourceLocator. Exclusive types reject an overlapping episode of the same asserter only. |
| module | [D14](../modules/D14.md) |
| stored direction | [ModelVersion](../nodes/ModelVersion.md) → [ModelVersion](../nodes/ModelVersion.md) (always from → to) |
| edge properties | [AssertedEdgeProperties](../edge-properties/AssertedEdgeProperties.md) |
| cardinality | many |
| temporal | **episode** |
| projection gate | (none) |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_BUILT_ON_MODEL_assertion`, `rel_BUILT_ON_MODEL_uid`, `rel_BUILT_ON_MODEL_writer` |
| write with | `edge.assert` |

## Stored direction and GraphQL fields

- Stored: `(:ModelVersion)-[:BUILT_ON_MODEL]->(:ModelVersion)`.
- Fields in the stored direction (OUT): `ModelVersion.builtOn (OUT)`
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): (none)

## Endpoints (1 declared, 1 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:BUILT_ON_MODEL --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [ModelVersion](../nodes/ModelVersion.md) | [ModelVersion](../nodes/ModelVersion.md) | 1 |

## Authorization and evidence

- Each stored edge is authorized by exactly one Assertion (`r.assertionUid`) with predicate [BUILT_ON_MODEL](../predicates/BUILT_ON_MODEL.md) (authorizing); the Assertion cites its evidence: `(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.

## Temporal rule

- episode: edge carries valid time (validFrom/validTo with basis/precision) and recorded time
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `Q-D14-10`
(none)

## Forbidden implications

(none)

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:registers/relationship-register.yaml#BUILT_ON_MODEL`
- `release:rules/temporal-rules.yaml#BUILT_ON_MODEL`
- `release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)`
