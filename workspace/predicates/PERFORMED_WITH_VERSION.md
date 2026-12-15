---
id: "pred:PERFORMED_WITH_VERSION"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PERFORMED_WITH_VERSION"]
aliases: ["performed with version"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:0e7cf206c224cecabd797bc28169d6f7e6b5c54308552a5e922ba9cc392f8742"
---
# Predicate PERFORMED_WITH_VERSION

| | |
| --- | --- |
| id | `pred:PERFORMED_WITH_VERSION` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [LabTest](../nodes/LabTest.md) |
| object types | [AlgorithmVersion](../nodes/AlgorithmVersion.md), [AssayVersion](../nodes/AssayVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-DX-01`, `CQ-DX-02`, `CQ-DX-03`, `CQ-DX-04`, `Q-D2-03`, `Q-D4-01`, `Q-D4-02`, `Q-D4-04`, `Q-D4-06`, `Q-D4-11`, `Q-D4-20`, `Q-D4-23`, `Q-D4-26` |

## Typed edge or Assertion only

A typed edge exists: [PERFORMED_WITH_VERSION](../relationships/PERFORMED_WITH_VERSION.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'PERFORMED_WITH_VERSION'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PERFORMED_WITH_VERSION`
