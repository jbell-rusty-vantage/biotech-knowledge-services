---
id: "pred:LISTING_FOR"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#LISTING_FOR"]
aliases: ["listing for"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:7d424ca574733040588620ba07c43c229cbd389f01ea930ffd83cf61d5bb0463"
---
# Predicate LISTING_FOR

| | |
| --- | --- |
| id | `pred:LISTING_FOR` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [MerchantListing](../nodes/MerchantListing.md) |
| object types | [Package](../nodes/Package.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-17`, `CQ-CM-02`, `CQ-CM-04`, `CQ-PF-02`, `CQ-RC-06`, `Q-D5-01`, `Q-D5-04`, `Q-D5-06`, `Q-D5-08`, `Q-D5-13`, `Q-D5-14`, `Q-D5-20`, `Q-D5-22`, `Q-D5-23`, `Q-D6-02`, `Q-D6-05`, `Q-D6-06`, `Q-D6-13`, `Q-D6-15`, `Q-D6-19`, `Q-D6-20`, `Q-D6-21` |

## Typed edge or Assertion only

A typed edge exists: [LISTING_FOR](../relationships/LISTING_FOR.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'LISTING_FOR'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#LISTING_FOR`
