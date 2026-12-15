---
id: "pred:TERMS_STATED"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#TERMS_STATED"]
aliases: ["terms stated"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:c7ce57d9d24e706747d902e204b2f6aab5f49ea78219293c6015ab62b8df0ab6"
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
