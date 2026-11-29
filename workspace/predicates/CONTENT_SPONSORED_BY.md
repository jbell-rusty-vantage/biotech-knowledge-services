---
id: "pred:CONTENT_SPONSORED_BY"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CONTENT_SPONSORED_BY"]
aliases: ["content sponsored by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:3efff4cbaae0ffbf0bf03a219906b417b334baf89c225e875b8c8311f92888b0"
---
# Predicate CONTENT_SPONSORED_BY

| | |
| --- | --- |
| id | `pred:CONTENT_SPONSORED_BY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D9](../modules/D9.md) |
| subject types | [MediaWork](../nodes/MediaWork.md) |
| object types | [Brand](../nodes/Brand.md), [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CL-05`, `CQ-CL-08`, `Q-D9-06` |

## Typed edge or Assertion only

A typed edge exists: [CONTENT_SPONSORED_BY](../relationships/CONTENT_SPONSORED_BY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'CONTENT_SPONSORED_BY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CONTENT_SPONSORED_BY`
