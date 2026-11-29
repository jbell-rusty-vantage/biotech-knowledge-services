---
id: "pred:OWNS_BRAND"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#OWNS_BRAND"]
aliases: ["owns brand"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:611f2aace42ed632369acd5250b7a049d165d05151c1afe8787f0a36eea5b8b7"
---
# Predicate OWNS_BRAND

| | |
| --- | --- |
| id | `pred:OWNS_BRAND` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [Brand](../nodes/Brand.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CL-05`, `CQ-EC-02`, `CQ-RC-06`, `Q-D5-01`, `Q-D5-04`, `Q-D5-06`, `Q-D5-08`, `Q-D5-13`, `Q-D5-14`, `Q-D5-20`, `Q-D5-22`, `Q-D5-23`, `Q-D7-06`, `Q-D7-10`, `Q-D7-11`, `Q-D7-19`, `Q-D9-02` |

## Typed edge or Assertion only

A typed edge exists: [OWNS_BRAND](../relationships/OWNS_BRAND.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'OWNS_BRAND'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OWNS_BRAND`
