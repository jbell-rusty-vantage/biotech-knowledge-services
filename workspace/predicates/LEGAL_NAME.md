---
id: "pred:LEGAL_NAME"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#LEGAL_NAME"]
aliases: ["legal name"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:761249599bf7b0de622745a4efa888243a8e48d05b8569e0a641e809148949ca"
---
# Predicate LEGAL_NAME

| | |
| --- | --- |
| id | `pred:LEGAL_NAME` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EC-02`, `Q-D7-09` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#LEGAL_NAME`
