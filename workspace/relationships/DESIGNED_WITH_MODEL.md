---
id: "rel:DESIGNED_WITH_MODEL"
kind: "relationship"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:registers/relationship-register.yaml#DESIGNED_WITH_MODEL","release:rules/temporal-rules.yaml#DESIGNED_WITH_MODEL","release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)"]
aliases: ["designed with model"]
capabilities: ["get","neighbors","slice","find","propose:edge.assert"]
cardDigest: "sha256:7eb2e9842e60d8275cb1ee86d1def4cbd1052a2c6aa83bcb00222dc42e0a017d"
---
# Relationship DESIGNED_WITH_MODEL



| | |
| --- | --- |
| id | `rel:DESIGNED_WITH_MODEL` |
| class | **asserted** — One Assertion per episode (assertionKind RELATIONSHIP, predicate = the edge type, ASSERTED_BY, HAS_SUBJECT, HAS_OBJECT). The edge carries relationshipUid, assertionUid and recordedFrom; episode types (AssertedEdgeProperties and module episode profiles) also carry the validity copied from the Assertion. At least one HAS_EVIDENCE {role: SUPPORTS} to a SourceLocator. Exclusive types reject an overlapping episode of the same asserter only. |
| module | [D14](../modules/D14.md) |
| stored direction | [ChemicalSubstance](../nodes/ChemicalSubstance.md) \| [MolecularEntity](../nodes/MolecularEntity.md) \| [Intervention](../nodes/Intervention.md) → [ModelVersion](../nodes/ModelVersion.md) (always from → to) |
| edge properties | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) |
| cardinality | many |
| temporal | **recorded-only** |
| projection gate | `SUPPORT` |
| interface endpoints | (none) |
| registered | yes (relationship register) |
| required indexes | `rel_DESIGNED_WITH_MODEL_assertion`, `rel_DESIGNED_WITH_MODEL_uid`, `rel_DESIGNED_WITH_MODEL_writer` |
| write with | `edge.assert` |

## Stored direction and GraphQL fields

- Stored: `(:ChemicalSubstance)-[:DESIGNED_WITH_MODEL]->(:ModelVersion)` (other declared endpoints below).
- Fields in the stored direction (OUT): (none)
- Inverse GraphQL fields (IN; read the stored edge backwards, never a second edge): `ModelVersion.designedInterventions (IN)`, `ModelVersion.designedMolecularEntities (IN)`, `ModelVersion.designedSubstances (IN)`

## Endpoints (3 declared, 3 concrete pairs)

Interface and union endpoints are not expanded here; expand with `bks-schema neighbors rel:DESIGNED_WITH_MODEL --expand`.

| from | to | concrete pairs |
| --- | --- | --- |
| [ChemicalSubstance](../nodes/ChemicalSubstance.md) | [ModelVersion](../nodes/ModelVersion.md) | 1 |
| [Intervention](../nodes/Intervention.md) | [ModelVersion](../nodes/ModelVersion.md) | 1 |
| [MolecularEntity](../nodes/MolecularEntity.md) | [ModelVersion](../nodes/ModelVersion.md) | 1 |

## Authorization and evidence

- Each stored edge is authorized by exactly one Assertion (`r.assertionUid`) with predicate [DESIGNED_WITH_MODEL](../predicates/DESIGNED_WITH_MODEL.md) (authorizing); the Assertion cites its evidence: `(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.

## Temporal rule

- recorded-only: edge carries recorded time only (recordedFrom/recordedTo); valid time, when needed, is read from the authorizing Assertion via r.assertionUid
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Questions and read patterns

- Questions: `Q-D14-02`
(none)

## Forbidden implications

- `DESIGNED_WITH_MODEL` does NOT imply `HAS_APPROVED_INDICATION`
- `INVOLVES` does NOT imply `DESIGNED_WITH_MODEL`
- `USES_MODEL` does NOT imply `DESIGNED_WITH_MODEL`

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:registers/relationship-register.yaml#DESIGNED_WITH_MODEL`
- `release:rules/temporal-rules.yaml#DESIGNED_WITH_MODEL`
- `release:sdl/modules/D14.graphql#L34-L107 (ModelVersion)`
