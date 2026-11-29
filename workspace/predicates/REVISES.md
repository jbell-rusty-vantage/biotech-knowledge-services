---
id: "pred:REVISES"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REVISES"]
aliases: ["revises"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:64bf29d2a36d712f732c8fc033a6917ceeeb36184d96c08c91ce2c2defce98c5"
---
# Predicate REVISES

| | |
| --- | --- |
| id | `pred:REVISES` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Publication](../nodes/Publication.md) |
| object types | [Publication](../nodes/Publication.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EV-05`, `Q-D3-03`, `Q-D3-11`, `Q-D3-12` |

## Typed edge or Assertion only

A typed edge exists: [REVISES](../relationships/REVISES.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'REVISES'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REVISES`
