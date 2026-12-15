---
id: "pred:ISSUED_BY"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ISSUED_BY"]
aliases: ["issued by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:b67dd980eb040f4a279933c99c7c465c2f6499340a4d295dd9b9887907a54e35"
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
