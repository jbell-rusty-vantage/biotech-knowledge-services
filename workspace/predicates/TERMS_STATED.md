---
id: "pred:TERMS_STATED"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#TERMS_STATED"]
aliases: ["terms stated"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:fe55323e3ce5732d578c693a16a7ddbab00c97e7727be95103bd894d4ad99ccd"
---
# Predicate TERMS_STATED

| | |
| --- | --- |
| id | `pred:TERMS_STATED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md), [DataAssetVersion](../nodes/DataAssetVersion.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | `component`, `termsClass` · required `component`, `termsClass` |
| aliases | (none) |
| questions | `Q-D14-01`, `Q-D14-12` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#TERMS_STATED`
