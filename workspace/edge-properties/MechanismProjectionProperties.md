---
id: "edge:MechanismProjectionProperties"
kind: "edge-properties"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L214-L231"]
aliases: ["mechanism projection properties"]
capabilities: ["get"]
cardDigest: "sha256:8bd69d13152f18860751a19fac90eb181a8a40f8e5901162adadf138a4bfd40e"
---
# Edge properties MechanismProjectionProperties

Derived mechanism projection (AFFECTS_MECHANISM), recorded time only, read-only, regenerable by a PROJECTION Activity. Kernel DerivedEdgeProperties fields first, verbatim (derivationRule names method + version, e.g. `d2.affects-mechanism/v1`; derivedFromAssertionUids lists every input Assertion). The summary fields are computed from the input Assertions and their MechanismEvidenceContexts and exist because questions filter on them (Q-D2-02 direction and highest setting; CQ-MX-05 best basis; Q-D2-06 human yes/no). A superset of kernel DerivedEdgeProperties, an M11 base (R-47). `score` stays null on this edge: it links two domain entities, so the executor validates score = null (00-DIRECTIVE 3.6); support scores and rankings (Q-D2-18) are D10 Association records (EVIDENCE_AGGREGATE, one per modulator × mechanism). `direction` is D3 EstimateDirection (R-59): direction of change, never benefit or harm. Questions: CQ-MX-05, Q-D2-02, Q-D2-03, Q-D2-06.

| | |
| --- | --- |
| id | `edge:MechanismProjectionProperties` · raw SDL [sdl:MechanismProjectionProperties](../sdl/MechanismProjectionProperties.graphql) |
| module | [D2](../modules/D2.md) |
| used by relationship types | [AFFECTS_MECHANISM](../relationships/AFFECTS_MECHANISM.md) |
| set by the executor | `projectionOfAssertionUid`, `derivationRule`, `derivedFromAssertionUids`, `derivedFromAssessmentUids`, `derivedAt`, `lastWriterRunId` |

## Properties (14)

| property | type | required | writable | description | source |
| --- | --- | --- | --- | --- | --- |
| `projectionOfAssertionUid` | `String` |  | create+update |  | D2.graphql:L215 |
| `derivationRule` | `String` |  | create+update |  | D2.graphql:L216 |
| `derivedFromAssertionUids` | `[String!]` |  | create+update |  | D2.graphql:L217 |
| `derivedFromAssessmentUids` | `[String!]` |  | create+update |  | D2.graphql:L218 |
| `score` | `Float` |  | create+update |  | D2.graphql:L219 |
| `derivedAt` | `DateTime` |  | create+update |  | D2.graphql:L220 |
| `lastWriterRunId` | `String` |  | create+update |  | D2.graphql:L221 |
| `direction` | [EstimateDirection](../vocabularies/EstimateDirection.md) |  | create+update |  | D2.graphql:L222 |
| `bestBasis` | [BasisKind](../vocabularies/BasisKind.md) |  | create+update | Strongest kernel BasisKind among the inputs, ranked by the one published kernel basis order (BasisKind docstring; R-25). | D2.graphql:L224 |
| `highestSetting` | [MechanismSetting](../vocabularies/MechanismSetting.md) |  | create+update |  | D2.graphql:L225 |
| `humanMeasured` | `Boolean` |  | create+update |  | D2.graphql:L226 |
| `nContexts` | `Int` |  | create+update |  | D2.graphql:L227 |
| `nHumanContexts` | `Int` |  | create+update |  | D2.graphql:L228 |
| `viaParticipant` | `Boolean` |  | create+update | True when the input assertions name a MolecularEntity or D1 metabolite that PARTICIPATES_IN the mechanism, not the mechanism itself. | D2.graphql:L230 |

## Declared on (1 fields)

- [Mechanism](../nodes/Mechanism.md).`affectedBy` ([AFFECTS_MECHANISM](../relationships/AFFECTS_MECHANISM.md))

## Source definition

- `release:sdl/modules/D2.graphql#L214-L231`
