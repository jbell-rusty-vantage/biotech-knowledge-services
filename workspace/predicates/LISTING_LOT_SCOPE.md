---
id: "pred:LISTING_LOT_SCOPE"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#LISTING_LOT_SCOPE"]
aliases: ["listing lot scope"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:3e3aa303828db4479138b2c97661a5e0370e55be8b2ebc5e905ca5cf0d2deb63"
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
