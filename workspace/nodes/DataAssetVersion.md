---
id: "node:DataAssetVersion"
kind: "node"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L117-L147","release:registers/node-register.yaml#DataAssetVersion","release:workspace-inputs/identity-rules.yaml#DataAssetVersion"]
aliases: ["data asset version","data-asset-version","dataassetversion"]
capabilities: ["get","neighbors","path","slice","find","propose:node.upsert","propose:identifier.attach"]
cardDigest: "sha256:949687873a53a9a4326d2c9de8bb1ed57e4a250b0c04f1c6c97c0379c52dcdba"
---
# DataAssetVersion

Purpose: one release or dated snapshot of a dataset or database used as a model input or benchmark source: OpenGenome2, Tahoe-100M, a PDB snapshot, OpenProteinSet, or a proprietary pool recorded as such (contents never captured). Identity rule (ID-19): (datasetKey, versionLabel), or (datasetKey, snapshotAt) for a living database; one DOI per version. A federated contribution never mints a data asset whose contents are captured. uid token: `data-asset-version`. Questions: Q-D14-03, Q-D14-05.

## Identity

| | |
| --- | --- |
| id | `node:DataAssetVersion` · raw SDL [sdl:DataAssetVersion](../sdl/DataAssetVersion.graphql) |
| module / domain | [D14](../modules/D14.md) / [Computational biology, AI models and evaluations](../domains/computational-biology.md) |
| uid | `hu:data-asset-version:<opaque>` |
| stored labels | `DataAssetVersion` `Entity` (primary `DataAssetVersion`) |
| archetype | Entity & Subjectable (versioned state; insert-only) |
| interfaces | [Entity](../interfaces/Entity.md), [Subjectable](../interfaces/Subjectable.md) |
| identity rule (register) | `(datasetKey, versionLabel)` + `else (datasetKey, snapshotAt)` |
| identity keys | `uid`, `name` |
| identifier schemes | `DOI` (active), `HUGGINGFACE_REPO` (disabled), `CELLXGENE_COLLECTION` (disabled) |
| name match (workspace rule) | `name` · uid slug from `name` · rules [identity-rules](../rules/identity-rules.md) |

## Properties (17)

### Identity

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `id` | `ID!` | yes | create+update |  | D14.graphql:L121 |
| `uid` | `String!` | yes | create+update |  | D14.graphql:L122 |

### Core

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `name` | `String` |  | create+update |  | D14.graphql:L123 |
| `lastWriterRunId` | `String` |  | create+update |  | D14.graphql:L125 |
| `datasetFamily` | `String!` | yes | create+update | Dataset name as sources write it (Tahoe-100M, OpenGenome2, PDB). | D14.graphql:L129 |
| `datasetKey` | `String!` | yes | create+update | Normalized dataset slug (tahoe-100m, opengenome2, pdb). | D14.graphql:L131 |
| `assetKind` | [DataAssetKind](../vocabularies/DataAssetKind.md) | yes | create+update |  | D14.graphql:L132 |
| `modalities` | [BioModality](../vocabularies/BioModality.md)[] |  | create+update |  | D14.graphql:L133 |
| `versionLabel` | `String` |  | create+update |  | D14.graphql:L134 |
| `snapshotAt` | `Date` |  | create+update | Snapshot or release date the source states (living databases are pinned by it). | D14.graphql:L136 |
| `recordCountStated` | `Float` |  | create+update | Payload copy of the stated record count; its unit is recordUnitText (cells, structures, nucleotides, experiments). | D14.graphql:L138 |
| `recordUnitText` | `String` |  | create+update |  | D14.graphql:L139 |
| `accessMode` | [DataAccessMode](../vocabularies/DataAccessMode.md) |  | create+update | Latest observed access mode; terms history is TERMS_STATED Assertions. | D14.graphql:L141 |
| `notReported` | [ModelField](../vocabularies/ModelField.md)[] |  | create+update |  | D14.graphql:L142 |

### Temporal

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `createdAt` | `DateTime` |  | create+update |  | D14.graphql:L126 |
| `updatedAt` | `DateTime` |  | create+update |  | D14.graphql:L127 |

### Operational

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `privacyClass` | [PrivacyClass](../vocabularies/PrivacyClass.md) |  | create+update |  | D14.graphql:L124 |

## Outgoing relationships (3)

Stored direction is this type -> target. Interface and union targets are collapsed; expand with `bks-schema neighbors node:DataAssetVersion --direction out --expand`.

| type | to | class | temporal | edge properties | declared on | write with |
| --- | --- | --- | --- | --- | --- | --- |
| [DATA_PROVIDED_BY](../relationships/DATA_PROVIDED_BY.md) | [Organization](Organization.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | DataAssetVersion.providers (OUT) | `edge.assert` |
| [HAS_IDENTIFIER](../relationships/HAS_IDENTIFIER.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Identifier](Identifier.md) | asserted | episode | [IdentifierLinkProperties](../edge-properties/IdentifierLinkProperties.md) | Identifier.identifies (IN) | `identifier.attach` |
| [WAS_GENERATED_BY](../relationships/WAS_GENERATED_BY.md) (via [Entity](../interfaces/Entity.md)) | [Activity](Activity.md) | structural | recorded-only |  | Activity.generated (IN) | planner-emitted (kernel plumbing) |

## Incoming relationships (12)

Stored direction is source -> this type. A field marked `(IN)` is the inverse GraphQL view of the stored edge.

| type | from | class | temporal | edge properties | declared on | write with |
| --- | --- | --- | --- | --- | --- | --- |
| [ASSERTED_BY](../relationships/ASSERTED_BY.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assertion](Assertion.md) | structural | recorded-only |  | Assertion.assertedBy (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Activity](Activity.md) | structural | recorded-only |  | Activity.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assessment](Assessment.md) | structural | recorded-only |  | Assessment.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Report](Report.md) | structural | recorded-only |  | Report.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [ReportItem](ReportItem.md) | structural | recorded-only |  | ReportItem.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSOCIATES](../relationships/ASSOCIATES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Association](Association.md) | derived | recorded-only | [DerivedEdgeProperties](../edge-properties/DerivedEdgeProperties.md) | Association.members (OUT) | read-only |
| [EVALUATES_ON](../relationships/EVALUATES_ON.md) | [BenchmarkVersion](BenchmarkVersion.md) | structural | recorded-only | [StructuralEdgeProperties](../edge-properties/StructuralEdgeProperties.md) | BenchmarkVersion.evaluatesOn (OUT) | `edge.structural` |
| [HAS_OBJECT](../relationships/HAS_OBJECT.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assertion](Assertion.md) | structural | recorded-only |  | Assertion.object (OUT) | planner-emitted (kernel plumbing) |
| [HAS_SUBJECT](../relationships/HAS_SUBJECT.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assertion](Assertion.md) | structural | recorded-only |  | Assertion.subject (OUT) | planner-emitted (kernel plumbing) |
| [MENTIONS](../relationships/MENTIONS.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Chunk](Chunk.md) | derived | recorded-only | [DerivedEdgeProperties](../edge-properties/DerivedEdgeProperties.md) | Chunk.mentions (OUT) | read-only |
| [STEP_USES](../relationships/STEP_USES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [ProtocolStep](ProtocolStep.md) | structural | recorded-only | [StructuralEdgeProperties](../edge-properties/StructuralEdgeProperties.md) | ProtocolStep.uses (OUT) | `edge.structural` |
| [TRAINED_ON](../relationships/TRAINED_ON.md) | [ModelVersion](ModelVersion.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | ModelVersion.trainedOn (OUT) | `edge.assert` |

## Legal predicates (5)

Predicates whose registered subject or object type is this type or an interface it implements. `typed-edge`: the fact is a stored relationship authorized by an Assertion with that predicate; `assertion-only`: no typed edge, the fact is `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate})-[:HAS_OBJECT]->(o)`.

| predicate | role | kind | route | registrar |
| --- | --- | --- | --- | --- |
| [BIOSAFETY_MEASURE_STATED](../predicates/BIOSAFETY_MEASURE_STATED.md) | subject | literal | literal | D14 |
| [DATA_PROVIDED_BY](../predicates/DATA_PROVIDED_BY.md) | subject | authorizing | typed-edge | D14 |
| [EVENT_ABOUT](../predicates/EVENT_ABOUT.md) | object | relationship | assertion-only | D13 |
| [TERMS_STATED](../predicates/TERMS_STATED.md) | subject | literal | literal | D14 |
| [TRAINED_ON](../predicates/TRAINED_ON.md) | object | authorizing | typed-edge | D14 |

## Evidence path

- Provenance requirement: WAS_GENERATED_BY the writing Activity on create and update (P9); node facts read as facts are FIELD Assertions with evidence (R-14); caches carry authority and method version
- Facts about a DataAssetVersion are Assertions with it as subject: `(:DataAssetVersion)<-[:HAS_SUBJECT]-(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.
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
- Proposal kinds: `node.upsert`, `identifier.attach`
- Fields a source may explicitly not report: `VERSION_LABEL`, `PARAMETER_COUNT`, `TRAINING_DATA`, `TRAINING_DATA_CUTOFF`, `TRAINING_COMPUTE`, `WEIGHTS_TERMS`, `CODE_TERMS`, `DATA_TERMS`, `ARCHITECTURE`, `RECORD_COUNT`, `SNAPSHOT_DATE`
- GraphQL `@mutation` flags are all off (lever L2) and grant nothing; creatability is the register's executor operations.

## Forbidden implications

- `DATA_PROVIDED_BY` does NOT imply `DEVELOPED_BY`
- `TRAINED_ON` does NOT imply `TERMS_STATED`
- `DERIVED_FROM_MODEL` does NOT imply `TERMS_STATED`

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:sdl/modules/D14.graphql#L117-L147`
- `release:registers/node-register.yaml#DataAssetVersion`
- `release:workspace-inputs/identity-rules.yaml#DataAssetVersion`
