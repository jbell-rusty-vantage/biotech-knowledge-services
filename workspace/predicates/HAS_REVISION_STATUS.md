---
id: "pred:HAS_REVISION_STATUS"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_REVISION_STATUS"]
aliases: ["has revision status"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:b5959866b9c0411b7e019014defb55a76c060514a7aa851d2d691c9d78c63e50"
---
# Predicate HAS_REVISION_STATUS

| | |
| --- | --- |
| id | `pred:HAS_REVISION_STATUS` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | [Source](../nodes/Source.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EV-05`, `CQ-MX-05`, `CQ-TM-02`, `Q-D12-09`, `Q-D12-10`, `Q-K-17`, `Q-K-22` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_REVISION_STATUS`
