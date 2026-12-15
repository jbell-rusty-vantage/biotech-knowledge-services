---
id: "pred:MANUFACTURER_UNNAMED"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MANUFACTURER_UNNAMED"]
aliases: ["manufacturer unnamed","CONTRACT_MANUFACTURING_UNNAMED","MANUFACTURER_STATEMENT","contract manufacturing unnamed","manufacturer statement"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:38cb43112c62b9f63330f596b0a7ef03b04dedc8f58818900b046519495aff23"
---
# Predicate MANUFACTURER_UNNAMED

| | |
| --- | --- |
| id | `pred:MANUFACTURER_UNNAMED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms |  |
| qualifiers | `manufacturingKind` |
| aliases | [CONTRACT_MANUFACTURING_UNNAMED](CONTRACT_MANUFACTURING_UNNAMED.md), [MANUFACTURER_STATEMENT](MANUFACTURER_STATEMENT.md) |
| questions | `CQ-MF-01`, `Q-D7-21` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (value fields) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MANUFACTURER_UNNAMED`
