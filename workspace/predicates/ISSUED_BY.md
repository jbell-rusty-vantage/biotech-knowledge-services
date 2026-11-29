---
id: "pred:ISSUED_BY"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ISSUED_BY"]
aliases: ["issued by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:ebd6b320b2821433afaf22674fe898295d83756b1cbeef0883f36e9aa28fb165"
---
# Predicate ISSUED_BY

| | |
| --- | --- |
| id | `pred:ISSUED_BY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [CertificationListing](../nodes/CertificationListing.md), [QualityResult](../nodes/QualityResult.md), [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-19`, `CQ-MF-02`, `CQ-PF-03a`, `Q-D8-02`, `Q-D8-05`, `Q-D8-06`, `Q-D8-12`, `Q-D8-22` |

## Typed edge or Assertion only

A typed edge exists: [ISSUED_BY](../relationships/ISSUED_BY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'ISSUED_BY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ISSUED_BY`
