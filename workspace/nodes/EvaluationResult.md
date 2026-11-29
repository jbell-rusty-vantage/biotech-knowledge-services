---
id: "node:EvaluationResult"
kind: "node"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L199-L231","release:registers/node-register.yaml#EvaluationResult","release:workspace-inputs/identity-rules.yaml#EvaluationResult"]
aliases: ["evaluation result","evaluation-result","evaluationresult"]
capabilities: ["get","neighbors","path","slice","find","propose:node.upsert"]
cardDigest: "sha256:24d79ec65f83076df86b50667974eb444660f34b101e0b26426f927e5c158d15"
---
# EvaluationResult

Purpose: one reported score of one ModelVersion on one BenchmarkVersion under one metric and subset. Insert-only (the D4 ReferenceIntervalVersion precedent). Who reported it is the asserter of its Assertions, never a field: self-reported is asserter ∈ the model's DEVELOPED_BY organizations, challenge-organizer is asserter ∈ ORGANIZES_BENCHMARK, else third party (computed at query time). Identity rule (ID-21): payloadHash over (model version uid, benchmark version uid, metricKey, subsetText, value, unitCode). uid token: `evaluation-result`. Questions: Q-D14-04.

## Identity

| | |
| --- | --- |
| id | `node:EvaluationResult` · raw SDL [sdl:EvaluationResult](../sdl/EvaluationResult.graphql) |
| module / domain | [D14](../modules/D14.md) / [Computational biology, AI models and evaluations](../domains/computational-biology.md) |
| uid | `hu:evaluation-result:<opaque>` |
| stored labels | `EvaluationResult` `Entity` (primary `EvaluationResult`) |
| archetype | Entity & Subjectable (versioned state; insert-only) |
| interfaces | [Entity](../interfaces/Entity.md), [Subjectable](../interfaces/Subjectable.md) |
| identity rule (register) | `payloadHash over (model version uid` + `benchmark version uid` + `metricKey` + `subsetText` + `value` + `unitCode)` |
| identity keys | `uid`, `value`, `name`, `metricKey`, `subsetText` |
| identifier schemes | (none) |
| name match (workspace rule) | `name` · uid slug from `name` · rules [identity-rules](../rules/identity-rules.md) |

## Properties (16)

### Identity

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `id` | `ID!` | yes | create+update |  | D14.graphql:L203 |
| `uid` | `String!` | yes | create+update |  | D14.graphql:L204 |
| `value` | `Float!` | yes | create+update |  | D14.graphql:L212 |

### Core

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `name` | `String` |  | create+update |  | D14.graphql:L205 |
| `lastWriterRunId` | `String` |  | create+update |  | D14.graphql:L207 |
| `metricKey` | `String!` | yes | create+update | Key into the versioned metric table (PR-12), e.g. rmsd-lt-2a-success, lddt-pli, spearman, pds. | D14.graphql:L211 |
| `unitCode` | `String` |  | create+update | UCUM code or '1' for dimensionless scores. | D14.graphql:L214 |
| `dispersionKind` | [DispersionKind](../vocabularies/DispersionKind.md) |  | create+update |  | D14.graphql:L215 |
| `lowerBound` | `Float` |  | create+update |  | D14.graphql:L216 |
| `upperBound` | `Float` |  | create+update |  | D14.graphql:L217 |
| `higherIsBetter` | `Boolean` |  | create+update |  | D14.graphql:L218 |
| `subsetText` | `String` |  | create+update | Subset or slice as stated (similarity bin 0-30, held-out targets, all). | D14.graphql:L220 |
| `payloadHash` | `String!` | yes | create+update | sha256:<hex> identity digest (ID-21). | D14.graphql:L222 |

### Temporal

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `createdAt` | `DateTime` |  | create+update |  | D14.graphql:L208 |
| `updatedAt` | `DateTime` |  | create+update |  | D14.graphql:L209 |

### Operational

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `privacyClass` | [PrivacyClass](../vocabularies/PrivacyClass.md) |  | create+update |  | D14.graphql:L206 |

## Outgoing relationships (4)

Stored direction is this type -> target. Interface and union targets are collapsed; expand with `bks-schema neighbors node:EvaluationResult --direction out --expand`.

| type | to | class | temporal | edge properties | declared on | write with |
| --- | --- | --- | --- | --- | --- | --- |
| [HAS_IDENTIFIER](../relationships/HAS_IDENTIFIER.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Identifier](Identifier.md) | asserted | episode | [IdentifierLinkProperties](../edge-properties/IdentifierLinkProperties.md) | Identifier.identifies (IN) | `identifier.attach` |
| [RESULT_OF_MODEL](../relationships/RESULT_OF_MODEL.md) | [ModelVersion](ModelVersion.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | EvaluationResult.model (OUT) | `edge.assert` |
| [RESULT_ON_BENCHMARK](../relationships/RESULT_ON_BENCHMARK.md) | [BenchmarkVersion](BenchmarkVersion.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | EvaluationResult.benchmark (OUT) | `edge.assert` |
| [WAS_GENERATED_BY](../relationships/WAS_GENERATED_BY.md) (via [Entity](../interfaces/Entity.md)) | [Activity](Activity.md) | structural | recorded-only |  | Activity.generated (IN) | planner-emitted (kernel plumbing) |

## Incoming relationships (10)

Stored direction is source -> this type. A field marked `(IN)` is the inverse GraphQL view of the stored edge.

| type | from | class | temporal | edge properties | declared on | write with |
| --- | --- | --- | --- | --- | --- | --- |
| [ASSERTED_BY](../relationships/ASSERTED_BY.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assertion](Assertion.md) | structural | recorded-only |  | Assertion.assertedBy (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Activity](Activity.md) | structural | recorded-only |  | Activity.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assessment](Assessment.md) | structural | recorded-only |  | Assessment.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Report](Report.md) | structural | recorded-only |  | Report.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSESSES](../relationships/ASSESSES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [ReportItem](ReportItem.md) | structural | recorded-only |  | ReportItem.about (OUT) | planner-emitted (kernel plumbing) |
| [ASSOCIATES](../relationships/ASSOCIATES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Association](Association.md) | derived | recorded-only | [DerivedEdgeProperties](../edge-properties/DerivedEdgeProperties.md) | Association.members (OUT) | read-only |
| [HAS_OBJECT](../relationships/HAS_OBJECT.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assertion](Assertion.md) | structural | recorded-only |  | Assertion.object (OUT) | planner-emitted (kernel plumbing) |
| [HAS_SUBJECT](../relationships/HAS_SUBJECT.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Assertion](Assertion.md) | structural | recorded-only |  | Assertion.subject (OUT) | planner-emitted (kernel plumbing) |
| [MENTIONS](../relationships/MENTIONS.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Chunk](Chunk.md) | derived | recorded-only | [DerivedEdgeProperties](../edge-properties/DerivedEdgeProperties.md) | Chunk.mentions (OUT) | read-only |
| [STEP_USES](../relationships/STEP_USES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [ProtocolStep](ProtocolStep.md) | structural | recorded-only | [StructuralEdgeProperties](../edge-properties/StructuralEdgeProperties.md) | ProtocolStep.uses (OUT) | `edge.structural` |

## Legal predicates (3)

Predicates whose registered subject or object type is this type or an interface it implements. `typed-edge`: the fact is a stored relationship authorized by an Assertion with that predicate; `assertion-only`: no typed edge, the fact is `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate})-[:HAS_OBJECT]->(o)`.

| predicate | role | kind | route | registrar |
| --- | --- | --- | --- | --- |
| [EVENT_ABOUT](../predicates/EVENT_ABOUT.md) | object | relationship | assertion-only | D13 |
| [RESULT_OF_MODEL](../predicates/RESULT_OF_MODEL.md) | subject | authorizing | typed-edge | D14 |
| [RESULT_ON_BENCHMARK](../predicates/RESULT_ON_BENCHMARK.md) | subject | authorizing | typed-edge | D14 |

## Evidence path

- Provenance requirement: WAS_GENERATED_BY the writing Activity on create and update (P9); node facts read as facts are FIELD Assertions with evidence (R-14); caches carry authority and method version
- Facts about a EvaluationResult are Assertions with it as subject: `(:EvaluationResult)<-[:HAS_SUBJECT]-(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.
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
- GraphQL `@mutation` flags are all off (lever L2) and grant nothing; creatability is the register's executor operations.

## Forbidden implications

- `RESULT_OF_MODEL` does NOT imply `HIT_RATE_CLAIMED`

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:sdl/modules/D14.graphql#L199-L231`
- `release:registers/node-register.yaml#EvaluationResult`
- `release:workspace-inputs/identity-rules.yaml#EvaluationResult`
