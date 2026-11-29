---
id: "pred:LISTING_PACKAGE_SIZES"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#LISTING_PACKAGE_SIZES"]
aliases: ["listing package sizes"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:c969d42b15d2bf4cdfcbbbaa3eec706b8b7a3a47787455a3df6802c5bd602b8b"
---
# Predicate LISTING_PACKAGE_SIZES

| | |
| --- | --- |
| id | `pred:LISTING_PACKAGE_SIZES` |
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

- `release:vocabularies/predicates.yaml#LISTING_PACKAGE_SIZES`
