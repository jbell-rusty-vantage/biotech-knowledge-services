---
id: "pred:LISTING_PACKAGE_SIZES"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#LISTING_PACKAGE_SIZES"]
aliases: ["listing package sizes"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:4949c2bd6ebc7ddd68b92e2102d33d1296ac2dcbcb1dc5293abc87057310fe55"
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
