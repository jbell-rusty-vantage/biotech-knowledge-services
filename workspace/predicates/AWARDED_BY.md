---
id: "pred:AWARDED_BY"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#AWARDED_BY"]
aliases: ["awarded by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:82a37ccb1f8dd9d017cbfb9059ec9088ad3cb9e3cdb48d4094d7e0117de478e3"
---
# Predicate AWARDED_BY

| | |
| --- | --- |
| id | `pred:AWARDED_BY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Award](../nodes/Award.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EC-04`, `Q-D7-05`, `Q-D7-15`, `Q-D7-22` |

## Typed edge or Assertion only

A typed edge exists: [AWARDED_BY](../relationships/AWARDED_BY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'AWARDED_BY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#AWARDED_BY`
