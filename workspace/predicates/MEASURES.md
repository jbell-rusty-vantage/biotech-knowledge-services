---
id: "pred:MEASURES"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURES"]
aliases: ["measures"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:f2f2dd998a1420c425e9c50a7ed00f35863dfa77ad5fd277e78c118aed35bf10"
---
# Predicate MEASURES

| | |
| --- | --- |
| id | `pred:MEASURES` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [OutcomeDefinition](../nodes/OutcomeDefinition.md) |
| object types | [Biomarker](../nodes/Biomarker.md), [Condition](../nodes/Condition.md), [Metric](../nodes/Metric.md), [Outcome](../nodes/Outcome.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-03`, `CQ-ST-06`, `Q-D3-04`, `Q-D3-05` |

## Typed edge or Assertion only

A typed edge exists: [MEASURES](../relationships/MEASURES.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'MEASURES'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MEASURES`
