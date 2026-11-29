---
id: "pred:STATUS_FROM"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#STATUS_FROM"]
aliases: ["status from"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:f57cdb5c404dd752267009bd1f716d61421a91590f41a619e2f39a46069ce5d7"
---
# Predicate STATUS_FROM

| | |
| --- | --- |
| id | `pred:STATUS_FROM` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [LegalStatus](../nodes/LegalStatus.md) |
| object types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-23`, `CQ-MF-02`, `CQ-PF-04`, `Q-D11-14`, `Q-D8-01`, `Q-D8-12`, `Q-D8-20`, `Q-D8-23` |

## Typed edge or Assertion only

A typed edge exists: [STATUS_FROM](../relationships/STATUS_FROM.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'STATUS_FROM'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#STATUS_FROM`
