---
id: "pred:OPERATIONALIZED_BY"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OPERATIONALIZED_BY"]
aliases: ["operationalized by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:3aee57ca7500a8ffd04a08e78353657b40551a7888d644f937072757aaf44f3b"
---
# Predicate OPERATIONALIZED_BY

| | |
| --- | --- |
| id | `pred:OPERATIONALIZED_BY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [Target](../nodes/Target.md) |
| object types | [Biomarker](../nodes/Biomarker.md), [Condition](../nodes/Condition.md), [Metric](../nodes/Metric.md), [Outcome](../nodes/Outcome.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D3-04`, `Q-D5-01`, `Q-D5-14`, `Q-D5-20` |

## Typed edge or Assertion only

A typed edge exists: [OPERATIONALIZED_BY](../relationships/OPERATIONALIZED_BY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'OPERATIONALIZED_BY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OPERATIONALIZED_BY`
