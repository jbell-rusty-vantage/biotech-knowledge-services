---
id: "pred:RECEIVES_VALUE_FROM"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RECEIVES_VALUE_FROM"]
aliases: ["receives value from"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:c81fcc845d5e3551611299c9f9edc3a8e414e0266984727e66f9e8ac71522549"
---
# Predicate RECEIVES_VALUE_FROM

| | |
| --- | --- |
| id | `pred:RECEIVES_VALUE_FROM` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Person](../nodes/Person.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-18`, `CQ-CL-05`, `CQ-EC-03`, `CQ-EC-04`, `Q-D2-21`, `Q-D5-13`, `Q-D7-06`, `Q-D7-07`, `Q-D7-16`, `Q-D7-18` |

## Typed edge or Assertion only

A typed edge exists: [RECEIVES_VALUE_FROM](../relationships/RECEIVES_VALUE_FROM.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'RECEIVES_VALUE_FROM'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RECEIVES_VALUE_FROM`
