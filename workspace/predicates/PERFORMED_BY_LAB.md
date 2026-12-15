---
id: "pred:PERFORMED_BY_LAB"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PERFORMED_BY_LAB"]
aliases: ["performed by lab"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:3d8b944bcc74bce30339f913999f9d052ccd6a24d7fc9774e63a62e4b66e5826"
---
# Predicate PERFORMED_BY_LAB

| | |
| --- | --- |
| id | `pred:PERFORMED_BY_LAB` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AssayVersion](../nodes/AssayVersion.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-DX-01`, `CQ-DX-03`, `Q-D4-04` |

## Typed edge or Assertion only

A typed edge exists: [PERFORMED_BY_LAB](../relationships/PERFORMED_BY_LAB.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'PERFORMED_BY_LAB'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PERFORMED_BY_LAB`
