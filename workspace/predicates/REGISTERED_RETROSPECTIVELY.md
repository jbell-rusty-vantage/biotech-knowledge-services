---
id: "pred:REGISTERED_RETROSPECTIVELY"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REGISTERED_RETROSPECTIVELY"]
aliases: ["registered retrospectively"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:956dc0ae40d9db85bc932c70600f9c6d5f8e231bd485bede975f3424854aee90"
---
# Predicate REGISTERED_RETROSPECTIVELY

| | |
| --- | --- |
| id | `pred:REGISTERED_RETROSPECTIVELY` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Study](../nodes/Study.md) |
| object types | (none) |
| literal forms | `valueBoolean` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueBoolean`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REGISTERED_RETROSPECTIVELY`
