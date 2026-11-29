---
id: "pred:RETAILER_DISCONTINUED"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RETAILER_DISCONTINUED"]
aliases: ["retailer discontinued"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:9c366b46a0a7851b7adb17c80cd930725bc75117c6e3e7fee1f4a2a19d59bef3"
---
# Predicate RETAILER_DISCONTINUED

| | |
| --- | --- |
| id | `pred:RETAILER_DISCONTINUED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [MerchantListing](../nodes/MerchantListing.md) |
| object types | (none) |
| literal forms | `valueBoolean` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CM-05`, `Q-D6-19` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueBoolean`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RETAILER_DISCONTINUED`
