---
id: "pred:LISTING_LOT_SCOPE"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#LISTING_LOT_SCOPE"]
aliases: ["listing lot scope"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:246ab3d9b90e309dcc48c92b0f9f99c4d50dfbc58094341427dd714e0e0a0d77"
---
# Predicate LISTING_LOT_SCOPE

| | |
| --- | --- |
| id | `pred:LISTING_LOT_SCOPE` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [CertificationListing](../nodes/CertificationListing.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-PF-03b` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#LISTING_LOT_SCOPE`
