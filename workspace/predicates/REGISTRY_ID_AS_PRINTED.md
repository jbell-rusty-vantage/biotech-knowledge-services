---
id: "pred:REGISTRY_ID_AS_PRINTED"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REGISTRY_ID_AS_PRINTED"]
aliases: ["registry id as printed"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:af6c06615afa12c537f2f30fe05e0a41ad215e965d399252589262f638434c3c"
---
# Predicate REGISTRY_ID_AS_PRINTED

| | |
| --- | --- |
| id | `pred:REGISTRY_ID_AS_PRINTED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Publication](../nodes/Publication.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ID-06`, `Q-D3-15` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REGISTRY_ID_AS_PRINTED`
