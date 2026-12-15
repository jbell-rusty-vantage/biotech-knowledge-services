---
id: "pred:CONTENT_SPONSORED_BY"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CONTENT_SPONSORED_BY"]
aliases: ["content sponsored by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:d0c2ee66096dee0a5541f56286c78f0a4e053e22c4472f38e6afc02487b344b2"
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
