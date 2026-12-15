---
id: "pred:PARENT_OF"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PARENT_OF"]
aliases: ["parent of"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:fee61d5d2c414bbc3806a57d7ec1f8f9a151cadb74aebdb901196467d4c92735"
---
# Predicate PARENT_OF

| | |
| --- | --- |
| id | `pred:PARENT_OF` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CL-05`, `CQ-CL-08`, `CQ-EC-02`, `CQ-EC-03`, `Q-D10-21`, `Q-D7-01`, `Q-D7-09`, `Q-D7-13`, `Q-D7-14`, `Q-D7-19`, `Q-D9-01`, `Q-K-15` |

## Typed edge or Assertion only

A typed edge exists: [PARENT_OF](../relationships/PARENT_OF.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'PARENT_OF'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PARENT_OF`
