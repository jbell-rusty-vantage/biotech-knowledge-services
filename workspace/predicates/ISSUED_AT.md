---
id: "pred:ISSUED_AT"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ISSUED_AT"]
aliases: ["issued at"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:2544d2cec0c5ec68a43b21744663b056df12b41b95ddea19850c577cfabbfcae"
---
# Predicate ISSUED_AT

| | |
| --- | --- |
| id | `pred:ISSUED_AT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | (none) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D8-01` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (value fields) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ISSUED_AT`
