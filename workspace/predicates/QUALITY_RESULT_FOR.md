---
id: "pred:QUALITY_RESULT_FOR"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#QUALITY_RESULT_FOR"]
aliases: ["quality result for"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:4f7d27ef34023426faf9a1ce63d2e7d919568ce3e1a17b6c824ea7eea3efebf2"
---
# Predicate QUALITY_RESULT_FOR

| | |
| --- | --- |
| id | `pred:QUALITY_RESULT_FOR` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [QualityResult](../nodes/QualityResult.md) |
| object types | [Lot](../nodes/Lot.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-19`, `CQ-MF-06`, `Q-D8-02`, `Q-D8-03`, `Q-D8-05`, `Q-D8-06`, `Q-D8-08`, `Q-D8-09`, `Q-D8-16`, `Q-D8-18`, `Q-D8-19`, `Q-D8-21`, `Q-D8-23` |

## Typed edge or Assertion only

A typed edge exists: [QUALITY_RESULT_FOR](../relationships/QUALITY_RESULT_FOR.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'QUALITY_RESULT_FOR'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#QUALITY_RESULT_FOR`
