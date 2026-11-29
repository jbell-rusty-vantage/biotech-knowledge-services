---
id: "task:interest-conflict-disclosure"
kind: "task"
module: null
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:workspace-inputs/task-routes.yaml#interest-conflict-disclosure"]
aliases: ["interest-conflict-disclosure","interest conflict disclosure"]
capabilities: ["get","slice","propose:edge.assert","propose:assertion.relate","propose:assessment.record"]
cardDigest: "sha256:92d5c6334c6bf3f08cc099a11ba5ed009a8365acab7525bbe856353535a5b496"
---
# Task: Record a financial interest or conflict and its disclosure

Id `task:interest-conflict-disclosure` · phase **ingestion** · domains [actors-and-institutions](../domains/actors-and-institutions.md), [sources-documents-and-media](../domains/sources-documents-and-media.md) · write route

A sourced interest is an asserted edge (HOLDS_ROLE, HOLDS_STAKE, RECEIVES_VALUE_FROM, CONTENT_SPONSORED_BY); whether it matters for a given claim occurrence is a CONFLICT_RELEVANCE Assessment (D7.conflict-relevance) with relevanceBasis, temporalOverlap and disclosureFinding facets.

## Elements

- Node types: [Person](../nodes/Person.md), [Organization](../nodes/Organization.md), [MediaWork](../nodes/MediaWork.md), [Assertion](../nodes/Assertion.md), [Assessment](../nodes/Assessment.md), [Brand](../nodes/Brand.md)
- Relationship types: [HOLDS_ROLE](../relationships/HOLDS_ROLE.md), [HOLDS_STAKE](../relationships/HOLDS_STAKE.md), [RECEIVES_VALUE_FROM](../relationships/RECEIVES_VALUE_FROM.md), [CONTENT_SPONSORED_BY](../relationships/CONTENT_SPONSORED_BY.md), [ASSESSES](../relationships/ASSESSES.md), [DERIVED_FROM](../relationships/DERIVED_FROM.md)
- Read operations (`bks kg read`): `node.resolve`, `node.neighbors`, `assertion.about`
- Proposal kinds (`biotech-knowledge-intent.v2`): `edge.assert`, `assertion.relate`, `assessment.record`
- Pending proposal kinds: `assertion.relate`, `assessment.record` — new or changed in v2; they need the S3 executor-v2 planner before they plan against the v2 IR

## Steps

1. `edge.assert` the interest with its source locator and validity; a disclosure or affiliate link alone is a disclosure Assertion with benefit NOT_STATED (MD-D7-05).
2. Record the relevance judgment as an Assessment that ASSESSES the speaker and the occurrence's Claim, DERIVED_FROM the occurrence and each interest Assertion; disclosureFinding uses INADEQUATE_DISCLOSURE_PER_REGULATOR (canonical spelling).

## Pitfalls

- An interest never implies a recommendation and a recommendation never implies an interest; unknown ties stay unknown until captured evidence (MD-D7-03).
- "An X company" without control evidence stays an assertion with unspecified relation scope; do not project PARENT_OF (MD-D7-07).

## Mandatory rules for this route

- [identity-rules](../rules/identity-rules.md)
- [ingestion-rules](../rules/ingestion-rules.md)
- [temporal-rules](../rules/temporal-rules.md)
- [evidence-path](../rules/evidence-path.md)

A budgeted slice keeps these rules even beyond its budget: `bks-schema slice --tasks interest-conflict-disclosure --out <dir>`.

## v1 navigation aliases

(none)
