---
id: "node:ModelVersion"
kind: "node"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L34-L107","release:registers/node-register.yaml#ModelVersion","release:workspace-inputs/identity-rules.yaml#ModelVersion"]
aliases: ["model version","model-version","modelversion"]
capabilities: ["get","neighbors","path","slice","find","propose:node.upsert"]
cardDigest: "sha256:474d1a81895adaab5988c62a2a8e56d73a6b8adf444fb7680920ab7839b13f35"
---
# ModelVersion

Purpose: one fixed realization of a computational model used in biology or drug discovery: a released checkpoint (Boltz-2, Evo 2 40B), a reimplementation (OpenFold3 of AlphaFold 3), a federated fine-tune, a hosted service pinned by observation date (AlphaFold Server), or an agent system (Kosmos, Biomni). The family is a property (familyKey), not a node (D4 AlgorithmVersion precedent, ID-10). Claims about the model (parameter count, hit rates, licence terms, training compute, biosafety measures) are Assertions with evidence, not fields; the fields below are filterable caches or payload the defining source states. Identity rule (ID-17): (familyKey, artifactKind, issuer, versionLabel) when a label exists; else (familyKey, artifactKind, issuer, versionPinnedAt) with versionBasis saying why. Distinct weights are a distinct version; a mirror or re-host stays distinct until an accepted EQUIVALENCE Assessment; a hosted endpoint's version is never inferred from its URL. uid token: `model-version`. Questions: Q-D14-01, Q-D14-02, Q-D14-03, Q-D14-04, Q-D14-10, Q-D14-11, Q-D14-12, Q-D14-14, Q-D14-15.

## Identity

| | |
| --- | --- |
| id | `node:ModelVersion` · raw SDL [sdl:ModelVersion](../sdl/ModelVersion.graphql) |
| module / domain | [D14](../modules/D14.md) / [Computational biology, AI models and evaluations](../domains/computational-biology.md) |
| uid | `hu:model-version:<opaque>` |
| stored labels | `ModelVersion` `Entity` (primary `ModelVersion`) |
| archetype | Entity & Subjectable (versioned state; insert-only) |
| interfaces | [Entity](../interfaces/Entity.md), [Subjectable](../interfaces/Subjectable.md) |
| identity rule (register) | `(familyKey, artifactKind, issuer, versionLabel)` + `else (familyKey, artifactKind, issuer, versionPinnedAt) with versionBasis` |
| identity keys | `uid`, `name` |
| identifier schemes | `HUGGINGFACE_REPO` (disabled), `GITHUB_REPO` (disabled), `SWHID` (disabled), `BIOIMAGE_IO` (disabled) |
| name match (workspace rule) | `name` · uid slug from `name` · rules [identity-rules](../rules/identity-rules.md) |

## Properties (23)

### Identity

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `id` | `ID!` | yes | create+update |  | D14.graphql:L38 |
| `uid` | `String!` | yes | create+update |  | D14.graphql:L39 |

### Core

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `name` | `String` |  | create+update |  | D14.graphql:L40 |
| `lastWriterRunId` | `String` |  | create+update |  | D14.graphql:L42 |
| `modelFamily` | `String!` | yes | create+update | Family name as sources write it (AlphaFold, ESM, Boltz, Evo, Chai). | D14.graphql:L46 |
| `familyKey` | `String!` | yes | create+update | Normalized family slug (alphafold, esm, boltz); questions group and filter by family. | D14.graphql:L48 |
| `artifactKind` | [ModelArtifactKind](../vocabularies/ModelArtifactKind.md) | yes | create+update |  | D14.graphql:L49 |
| `versionLabel` | `String` |  | create+update | Version label as published ('3', '2', '40B', 'v1.1', 'Preview 2'). | D14.graphql:L51 |
| `versionBasis` | [AlgorithmVersionBasis](../vocabularies/AlgorithmVersionBasis.md) | yes | create+update | Reused D4 enum: why this version is pinned (vendor string, publication, unversioned service endpoint, unlabeled change). | D14.graphql:L53 |
| `versionPinnedAt` | `Date` |  | create+update | Source-stated release or change date that pins this version (payload, not query validity). | D14.graphql:L55 |
| `inputModalities` | [BioModality](../vocabularies/BioModality.md)[] |  | create+update |  | D14.graphql:L56 |
| `outputModalities` | [BioModality](../vocabularies/BioModality.md)[] |  | create+update |  | D14.graphql:L57 |
| `tasks` | [ModelTask](../vocabularies/ModelTask.md)[] |  | create+update |  | D14.graphql:L58 |
| `architectureFamily` | [ArchitectureFamily](../vocabularies/ArchitectureFamily.md) |  | create+update |  | D14.graphql:L59 |
| `architectureText` | `String` |  | create+update | Architecture as the source describes it ('Pairformer + diffusion module', 'StripedHyena 2'). | D14.graphql:L61 |
| `parameterCountStated` | `Float` |  | create+update | Payload copy of the current PARAMETER_COUNT Assertion of the defining source; its basis (with or without embeddings, ensemble sum) stays on the Asser… | D14.graphql:L63 |
| `trainingDataCutoff` | `Date` |  | create+update | Training-data cutoff the defining source states (structure models: PDB release date cutoff). First-class for leakage analysis (PR-12). | D14.graphql:L65 |
| `trainingDataCutoffPrecision` | [TimePrecision](../vocabularies/TimePrecision.md) |  | create+update |  | D14.graphql:L66 |
| `weightsAccess` | [WeightsAccess](../vocabularies/WeightsAccess.md) |  | create+update | Latest observed weights access; the history is TERMS_STATED Assertions (ID-18). | D14.graphql:L68 |
| `notReported` | [ModelField](../vocabularies/ModelField.md)[] |  | create+update | Checked-and-not-reported fields (PR-05). | D14.graphql:L70 |

### Temporal

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `createdAt` | `DateTime` |  | create+update |  | D14.graphql:L43 |
| `updatedAt` | `DateTime` |  | create+update |  | D14.graphql:L44 |

### Operational

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `privacyClass` | [PrivacyClass](../vocabularies/PrivacyClass.md) |  | create+update |  | D14.graphql:L41 |

## Outgoing relationships (8)

Stored direction is this type -> target. Interface and union targets are collapsed; expand with `bks-schema neighbors node:ModelVersion --direction out --expand`.

| type | to | class | temporal | edge properties | declared on | write with |
| --- | --- | --- | --- | --- | --- | --- |
| [BUILT_ON_MODEL](../relationships/BUILT_ON_MODEL.md) | [ModelVersion](ModelVersion.md) | asserted | episode | [AssertedEdgeProperties](../edge-properties/AssertedEdgeProperties.md) | ModelVersion.builtOn (OUT) | `edge.assert` |
| [DERIVED_FROM_MODEL](../relationships/DERIVED_FROM_MODEL.md) | [ModelVersion](ModelVersion.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | ModelVersion.derivedFrom (OUT) | `edge.assert` |
| [DEVELOPED_BY](../relationships/DEVELOPED_BY.md) | [Organization](Organization.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | ModelVersion.developerOrganizations (OUT) | `edge.assert` |
| [DEVELOPED_BY](../relationships/DEVELOPED_BY.md) | [Person](Person.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | ModelVersion.developerPeople (OUT) | `edge.assert` |
| [HAS_IDENTIFIER](../relationships/HAS_IDENTIFIER.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Identifier](Identifier.md) | asserted | episode | [IdentifierLinkProperties](../edge-properties/IdentifierLinkProperties.md) | Identifier.identifies (IN) | `identifier.attach` |
| [MODEL_DISTRIBUTED_BY](../relationships/MODEL_DISTRIBUTED_BY.md) | [Organization](Organization.md) | asserted | episode | [AssertedEdgeProperties](../edge-properties/AssertedEdgeProperties.md) | ModelVersion.distributors (OUT) | `edge.assert` |
| [TRAINED_ON](../relationships/TRAINED_ON.md) | [DataAssetVersion](DataAssetVersion.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | ModelVersion.trainedOn (OUT) | `edge.assert` |
| [WAS_GENERATED_BY](../relationships/WAS_GENERATED_BY.md) (via [Entity](../interfaces/Entity.md)) | [Activity](Activity.md) | structural | recorded-only |  | Activity.generated (IN) | planner-emitted (kernel plumbing) |

## Incoming relationships (14)

Stored direction is source -> this type. A field marked `(IN)` is the inverse GraphQL view of the stored edge.

| type | from | class | temporal | edge properties | declared on | write with |
| --- | --- | --- | --- | --- | --- | --- |
| [ASSERTED_BY](../relationships/ASSERTED_BY.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assertion](Assertion.md) | structural | recorded-only |  | Assertion.assertedBy (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Activity](Activity.md) | structural | recorded-only |  | Activity.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assessment](Assessment.md) | structural | recorded-only |  | Assessment.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Report](Report.md) | structural | recorded-only |  | Report.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [ReportItem](ReportItem.md) | structural | recorded-only |  | ReportItem.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSOCIATES](../relationships/ASSOCIATES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Association](Association.md) | derived | recorded-only | [DerivedEdgeProperties](../edge-properties/DerivedEdgeProperties.md) | Association.members (OUT) | read-only |
| [DESIGNED_WITH_MODEL](../relationships/DESIGNED_WITH_MODEL.md) | [ChemicalSubstance](ChemicalSubstance.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | ModelVersion.designedSubstances (IN) | `edge.assert` |
| [DESIGNED_WITH_MODEL](../relationships/DESIGNED_WITH_MODEL.md) | [Intervention](Intervention.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | ModelVersion.designedInterventions (IN) | `edge.assert` |
| [DESIGNED_WITH_MODEL](../relationships/DESIGNED_WITH_MODEL.md) | [MolecularEntity](MolecularEntity.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | ModelVersion.designedMolecularEntities (IN) | `edge.assert` |
| [HAS_OBJECT](../relationships/HAS_OBJECT.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assertion](Assertion.md) | structural | recorded-only |  | Assertion.object (OUT) | planner-emitted (kernel plumbing) |
| [HAS_SUBJECT](../relationships/HAS_SUBJECT.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assertion](Assertion.md) | structural | recorded-only |  | Assertion.subject (OUT) | planner-emitted (kernel plumbing) |
| [MENTIONS](../relationships/MENTIONS.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Chunk](Chunk.md) | derived | recorded-only | [DerivedEdgeProperties](../edge-properties/DerivedEdgeProperties.md) | Chunk.mentions (OUT) | read-only |
| [RESULT_OF_MODEL](../relationships/RESULT_OF_MODEL.md) | [EvaluationResult](EvaluationResult.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | EvaluationResult.model (OUT) | `edge.assert` |
| [STEP_USES](../relationships/STEP_USES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [ProtocolStep](ProtocolStep.md) | structural | recorded-only | [StructuralEdgeProperties](../edge-properties/StructuralEdgeProperties.md) | ProtocolStep.uses (OUT) | `edge.structural` |

## Legal predicates (15)

Predicates whose registered subject or object type is this type or an interface it implements. `typed-edge`: the fact is a stored relationship authorized by an Assertion with that predicate; `assertion-only`: no typed edge, the fact is `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate})-[:HAS_OBJECT]->(o)`.

| predicate | role | kind | route | registrar |
| --- | --- | --- | --- | --- |
| [BIOSAFETY_MEASURE_STATED](../predicates/BIOSAFETY_MEASURE_STATED.md) | subject | literal | literal | D14 |
| [BUILT_ON_MODEL](../predicates/BUILT_ON_MODEL.md) | subject+object | authorizing | typed-edge | D14 |
| [DERIVED_FROM_MODEL](../predicates/DERIVED_FROM_MODEL.md) | subject+object | authorizing | typed-edge | D14 |
| [DESIGNED_WITH_MODEL](../predicates/DESIGNED_WITH_MODEL.md) | object | authorizing | typed-edge | D14 |
| [DEVELOPED_BY](../predicates/DEVELOPED_BY.md) | subject | authorizing | typed-edge | D14 |
| [EVENT_ABOUT](../predicates/EVENT_ABOUT.md) | object | relationship | assertion-only | D13 |
| [HIT_RATE_CLAIMED](../predicates/HIT_RATE_CLAIMED.md) | subject | literal | literal | D14 |
| [IMPLEMENTS_MODEL](../predicates/IMPLEMENTS_MODEL.md) | object | relationship | assertion-only | D14 |
| [MODEL_DISTRIBUTED_BY](../predicates/MODEL_DISTRIBUTED_BY.md) | subject | authorizing | typed-edge | D14 |
| [PARAMETER_COUNT](../predicates/PARAMETER_COUNT.md) | subject | literal | literal | D14 |
| [RESULT_OF_MODEL](../predicates/RESULT_OF_MODEL.md) | object | authorizing | typed-edge | D14 |
| [TERMS_STATED](../predicates/TERMS_STATED.md) | subject | literal | literal | D14 |
| [TRAINED_ON](../predicates/TRAINED_ON.md) | subject | authorizing | typed-edge | D14 |
| [TRAINING_COMPUTE_STATED](../predicates/TRAINING_COMPUTE_STATED.md) | subject | literal | literal | D14 |
| [USES_MODEL](../predicates/USES_MODEL.md) | object | relationship | assertion-only | D14 |

## Evidence path

- Provenance requirement: WAS_GENERATED_BY the writing Activity on create and update (P9); node facts read as facts are FIELD Assertions with evidence (R-14); caches carry authority and method version
- Facts about a ModelVersion are Assertions with it as subject: `(:ModelVersion)<-[:HAS_SUBJECT]-(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.
- An asserted edge from or to this type is authorized by exactly one Assertion (`r.assertionUid`); trace it with [the evidence path](../rules/evidence-path.md).

## Temporal and exclusivity

- Temporal scope of the node: **none** (time lives on the edges / Assertions that describe it).
- Valid time: (x.validFrom IS NULL OR x.validFrom <= $V) AND (x.validTo IS NULL OR x.validTo > $V); half-open; a null bound is unknown, never ongoing, and is returned flagged
- Recorded time: x.recordedAt <= $asOf AND (x.recordedTo IS NULL OR x.recordedTo > $asOf); current = x.recordedTo IS NULL (records with recordedAt/recordedTo: Assertion, Adjudication, Assessment, Report, Association, DecisionCriterion)
- Exclusive slots: (none)
- Rules: [temporal-rules](../rules/temporal-rules.md)

## Read patterns (0)

(none)

## Allowed executor proposals

- Executor operations (node register `mutations.executor`): `create`
- Policy: create only (insert-only versioned state)
- Proposal kinds: `node.upsert`
- Fields a source may explicitly not report: `VERSION_LABEL`, `PARAMETER_COUNT`, `TRAINING_DATA`, `TRAINING_DATA_CUTOFF`, `TRAINING_COMPUTE`, `WEIGHTS_TERMS`, `CODE_TERMS`, `DATA_TERMS`, `ARCHITECTURE`, `RECORD_COUNT`, `SNAPSHOT_DATE`
- GraphQL `@mutation` flags are all off (lever L2) and grant nothing; creatability is the register's executor operations.

## Forbidden implications

- `DESIGNED_WITH_MODEL` does NOT imply `HAS_APPROVED_INDICATION`
- `INVOLVES` does NOT imply `DESIGNED_WITH_MODEL`
- `HOLDS_STAKE` does NOT imply `DEVELOPED_BY`
- `HOLDS_STAKE` does NOT imply `MODEL_DISTRIBUTED_BY`
- `DATA_PROVIDED_BY` does NOT imply `DEVELOPED_BY`
- `TRAINED_ON` does NOT imply `TERMS_STATED`
- `DERIVED_FROM_MODEL` does NOT imply `TERMS_STATED`
- `RESULT_OF_MODEL` does NOT imply `HIT_RATE_CLAIMED`
- `USES_MODEL` does NOT imply `DESIGNED_WITH_MODEL`

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:sdl/modules/D14.graphql#L34-L107`
- `release:registers/node-register.yaml#ModelVersion`
- `release:workspace-inputs/identity-rules.yaml#ModelVersion`
