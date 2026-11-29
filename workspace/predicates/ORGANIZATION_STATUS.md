---
id: "pred:ORGANIZATION_STATUS"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ORGANIZATION_STATUS"]
aliases: ["organization status"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:55471e5cc233d946174f1980a941c4fb2b7be9d1605ac73a2a44107a7320e8bb"
---
# Predicate ORGANIZATION_STATUS

| | |
| --- | --- |
| id | `pred:ORGANIZATION_STATUS` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D7-09` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (value fields) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ORGANIZATION_STATUS`
