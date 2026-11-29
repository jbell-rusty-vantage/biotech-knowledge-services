---
id: "node:BenchmarkVersion"
kind: "node"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L158-L188","release:registers/node-register.yaml#BenchmarkVersion","release:workspace-inputs/identity-rules.yaml#BenchmarkVersion"]
aliases: ["benchmark version","benchmark-version","benchmarkversion"]
capabilities: ["get","neighbors","path","slice","find","propose:node.upsert"]
cardDigest: "sha256:98bbfb8f6150f92f9c30924ef089135b224aa9daf8baaa596a74a182f3fc085f"
---
# BenchmarkVersion

Purpose: one edition of an evaluation with its split and metric definitions: PoseBusters v2, Runs N' Poses, ProteinGym substitutions, the CASP16 ligand category, the Virtual Cell Challenge 2025 and 2026 (separate versions because the 2026 metrics were revised), BixBench and BixBench3. Metric keys point into the versioned metric table (PR-12), not nodes. Identity rule (ID-20): (benchmarkKey, editionLabel, splitDefinitionDigest); changed metric definitions or splits mint a new version. The organizer is the ORGANIZES_BENCHMARK Assertion (assertion-only). uid token: `benchmark-version`. Questions: Q-D14-04.

## Identity

| | |
| --- | --- |
| id | `node:BenchmarkVersion` · raw SDL [sdl:BenchmarkVersion](../sdl/BenchmarkVersion.graphql) |
| module / domain | [D14](../modules/D14.md) / [Computational biology, AI models and evaluations](../domains/computational-biology.md) |
| uid | `hu:benchmark-version:<opaque>` |
| stored labels | `BenchmarkVersion` `Entity` (primary `BenchmarkVersion`) |
| archetype | Entity & Subjectable (versioned state; insert-only) |
| interfaces | [Entity](../interfaces/Entity.md), [Subjectable](../interfaces/Subjectable.md) |
| identity rule (register) | `(benchmarkKey, editionLabel, splitDefinitionDigest)` |
| identity keys | `uid`, `name` |
| identifier schemes | `GITHUB_REPO` (disabled) |
| name match (workspace rule) | `name` · uid slug from `name` · rules [identity-rules](../rules/identity-rules.md) |

## Properties (16)

### Identity

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `id` | `ID!` | yes | create+update |  | D14.graphql:L162 |
| `uid` | `String!` | yes | create+update |  | D14.graphql:L163 |

### Core

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `name` | `String` |  | create+update |  | D14.graphql:L164 |
| `lastWriterRunId` | `String` |  | create+update |  | D14.graphql:L166 |
| `benchmarkFamily` | `String!` | yes | create+update |  | D14.graphql:L169 |
| `benchmarkKey` | `String!` | yes | create+update | Normalized benchmark slug (posebusters, runs-n-poses, proteingym, virtual-cell-challenge). | D14.graphql:L171 |
| `benchmarkKind` | [BenchmarkKind](../vocabularies/BenchmarkKind.md) | yes | create+update |  | D14.graphql:L172 |
| `editionLabel` | `String` |  | create+update | Edition or version label ('v2', '2026', 'CASP16'). | D14.graphql:L174 |
| `splitKind` | [SplitKind](../vocabularies/SplitKind.md) |  | create+update |  | D14.graphql:L175 |
| `metricKeys` | `[String!]` |  | create+update | Keys of the versioned metric table this edition defines (eval-metrics table, PR-12). | D14.graphql:L177 |
| `splitDefinitionDigest` | `String` |  | create+update | sha256:<hex> over the canonical split definition the source publishes (part of identity). | D14.graphql:L179 |
| `taskText` | `String` |  | create+update | Task as the benchmark states it. | D14.graphql:L181 |
| `dataAsOf` | `Date` |  | create+update | Date of the newest data the edition uses (for leakage checks against ModelVersion.trainingDataCutoff, PR-12). | D14.graphql:L183 |

### Temporal

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `createdAt` | `DateTime` |  | create+update |  | D14.graphql:L167 |
| `updatedAt` | `DateTime` |  | create+update |  | D14.graphql:L168 |

### Operational

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `privacyClass` | [PrivacyClass](../vocabularies/PrivacyClass.md) |  | create+update |  | D14.graphql:L165 |

## Outgoing relationships (3)

Stored direction is this type -> target. Interface and union targets are collapsed; expand with `bks-schema neighbors node:BenchmarkVersion --direction out --expand`.

| type | to | class | temporal | edge properties | declared on | write with |
| --- | --- | --- | --- | --- | --- | --- |
| [EVALUATES_ON](../relationships/EVALUATES_ON.md) | [DataAssetVersion](DataAssetVersion.md) | structural | recorded-only | [StructuralEdgeProperties](../edge-properties/StructuralEdgeProperties.md) | BenchmarkVersion.evaluatesOn (OUT) | `edge.structural` |
| [HAS_IDENTIFIER](../relationships/HAS_IDENTIFIER.md) (via [Subjectable](../interfaces/Subjectable.md)) | [Identifier](Identifier.md) | asserted | episode | [IdentifierLinkProperties](../edge-properties/IdentifierLinkProperties.md) | Identifier.identifies (IN) | `identifier.attach` |
| [WAS_GENERATED_BY](../relationships/WAS_GENERATED_BY.md) (via [Entity](../interfaces/Entity.md)) | [Activity](Activity.md) | structural | recorded-only |  | Activity.generated (IN) | planner-emitted (kernel plumbing) |

## Incoming relationships (11)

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
| [RESULT_ON_BENCHMARK](../relationships/RESULT_ON_BENCHMARK.md) | [EvaluationResult](EvaluationResult.md) | asserted | recorded-only | [AssertedRecordedProperties](../edge-properties/AssertedRecordedProperties.md) | EvaluationResult.benchmark (OUT) | `edge.assert` |
| [STEP_USES](../relationships/STEP_USES.md) (via [Subjectable](../interfaces/Subjectable.md)) | [ProtocolStep](ProtocolStep.md) | structural | recorded-only | [StructuralEdgeProperties](../edge-properties/StructuralEdgeProperties.md) | ProtocolStep.uses (OUT) | `edge.structural` |

## Legal predicates (3)

Predicates whose registered subject or object type is this type or an interface it implements. `typed-edge`: the fact is a stored relationship authorized by an Assertion with that predicate; `assertion-only`: no typed edge, the fact is `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate})-[:HAS_OBJECT]->(o)`.

| predicate | role | kind | route | registrar |
| --- | --- | --- | --- | --- |
| [EVENT_ABOUT](../predicates/EVENT_ABOUT.md) | object | relationship | assertion-only | D13 |
| [ORGANIZES_BENCHMARK](../predicates/ORGANIZES_BENCHMARK.md) | object | relationship | assertion-only | D14 |
| [RESULT_ON_BENCHMARK](../predicates/RESULT_ON_BENCHMARK.md) | object | authorizing | typed-edge | D14 |

## Evidence path

- Provenance requirement: WAS_GENERATED_BY the writing Activity on create and update (P9); node facts read as facts are FIELD Assertions with evidence (R-14); caches carry authority and method version
- Facts about a BenchmarkVersion are Assertions with it as subject: `(:BenchmarkVersion)<-[:HAS_SUBJECT]-(:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)<-[:HAS_SNAPSHOT]-(:Source)`.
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

(none)

## Tasks

(none)

## v1 navigation aliases

(none)

## Source definition

- `release:sdl/modules/D14.graphql#L158-L188`
- `release:registers/node-register.yaml#BenchmarkVersion`
- `release:workspace-inputs/identity-rules.yaml#BenchmarkVersion`
