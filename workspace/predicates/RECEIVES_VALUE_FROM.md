---
id: "pred:RECEIVES_VALUE_FROM"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RECEIVES_VALUE_FROM"]
aliases: ["receives value from"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:918e70742a226e3c5d2d0522ce845f2afd3c8f4c89b3feb1af7367643bd2ee53"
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
