---
id: "pred:REPORTS_ON"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_ON"]
aliases: ["reports on"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:ec7efa4fd8c421d8b14dac856c3279c7768f91be8b77b72943ea84b43b703aa5"
---
# Predicate REPORTS_ON

| | |
| --- | --- |
| id | `pred:REPORTS_ON` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Publication](../nodes/Publication.md) |
| object types | [Study](../nodes/Study.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-04`, `CQ-ST-04`, `CQ-ST-07`, `Q-D11-02`, `Q-D3-02`, `Q-D3-03`, `Q-D3-18` |

## Typed edge or Assertion only

A typed edge exists: [REPORTS_ON](../relationships/REPORTS_ON.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'REPORTS_ON'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTS_ON`
