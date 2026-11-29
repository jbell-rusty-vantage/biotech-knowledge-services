---
id: "pred:BUSINESS_MODEL_STATED"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#BUSINESS_MODEL_STATED"]
aliases: ["business model stated"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:8edff95aff546193e579e8246604ae1404ee6ea32640a8ba2adf2e6d2e0a3881"
---
# Predicate BUSINESS_MODEL_STATED

| | |
| --- | --- |
| id | `pred:BUSINESS_MODEL_STATED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | `businessModel` · required `businessModel` |
| aliases | (none) |
| questions | `Q-D14-07`, `Q-D14-08` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#BUSINESS_MODEL_STATED`
