---
id: "pred:MANUFACTURER_UNNAMED"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MANUFACTURER_UNNAMED"]
aliases: ["manufacturer unnamed","CONTRACT_MANUFACTURING_UNNAMED","MANUFACTURER_STATEMENT","contract manufacturing unnamed","manufacturer statement"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:a65672b7d21fbb78f7f89b8318f2ff4ab6104cca211403b5a84d22ec13a915af"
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
