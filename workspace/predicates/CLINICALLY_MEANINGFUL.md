---
id: "pred:CLINICALLY_MEANINGFUL"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CLINICALLY_MEANINGFUL"]
aliases: ["clinically meaningful"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:49f5730b795862c3aad73e62621d1d9367772d4557e6da3c4e721fce4eb8f8f0"
---
# Predicate CLINICALLY_MEANINGFUL

| | |
| --- | --- |
| id | `pred:CLINICALLY_MEANINGFUL` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [StudyResult](../nodes/StudyResult.md) |
| object types | (none) |
| literal forms | `valueBoolean` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-10` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueBoolean`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CLINICALLY_MEANINGFUL`
