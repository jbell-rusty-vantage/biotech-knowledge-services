---
id: "pred:REFLECTS_MECHANISM"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REFLECTS_MECHANISM"]
aliases: ["reflects mechanism"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:d35a71b5dc76cc284fabb4608d5bfdf1732e0c1f11d58c4e1d8e622ac27534f7"
---
# Predicate REFLECTS_MECHANISM

| | |
| --- | --- |
| id | `pred:REFLECTS_MECHANISM` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [Biomarker](../nodes/Biomarker.md) |
| object types | [Mechanism](../nodes/Mechanism.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-08`, `Q-D2-02`, `Q-D2-03`, `Q-D4-01`, `Q-D4-17` |

## Typed edge or Assertion only

A typed edge exists: [REFLECTS_MECHANISM](../relationships/REFLECTS_MECHANISM.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'REFLECTS_MECHANISM'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REFLECTS_MECHANISM`
