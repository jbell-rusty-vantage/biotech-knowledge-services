---
id: "pred:SELLER_OF_RECORD"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#SELLER_OF_RECORD"]
aliases: ["seller of record"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:fb7707aa1f896cab65c53a3374df7f7e4d9dd1a601a93ca6abee875e06a8b048"
---
# Predicate SELLER_OF_RECORD

| | |
| --- | --- |
| id | `pred:SELLER_OF_RECORD` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Offer](../nodes/Offer.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CM-01`, `CQ-RC-06`, `Q-D5-01`, `Q-D5-04`, `Q-D5-06`, `Q-D5-08`, `Q-D5-13`, `Q-D5-14`, `Q-D5-20`, `Q-D5-22`, `Q-D5-23`, `Q-D6-06`, `Q-D6-16`, `Q-D6-20`, `Q-D9-02`, `Q-D9-21` |

## Typed edge or Assertion only

A typed edge exists: [SELLER_OF_RECORD](../relationships/SELLER_OF_RECORD.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'SELLER_OF_RECORD'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#SELLER_OF_RECORD`
