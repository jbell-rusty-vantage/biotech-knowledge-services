---
id: "pred:NAMES_RESPONSIBLE_PARTY"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#NAMES_RESPONSIBLE_PARTY"]
aliases: ["names responsible party"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:1827b0ef1740e72cddb78837a61d88636638c7359fd15984e0b33e189068077d"
---
# Predicate NAMES_RESPONSIBLE_PARTY

| | |
| --- | --- |
| id | `pred:NAMES_RESPONSIBLE_PARTY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [LabelVersion](../nodes/LabelVersion.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D6-04`, `Q-D6-16`, `Q-D9-02` |

## Typed edge or Assertion only

A typed edge exists: [NAMES_RESPONSIBLE_PARTY](../relationships/NAMES_RESPONSIBLE_PARTY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'NAMES_RESPONSIBLE_PARTY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#NAMES_RESPONSIBLE_PARTY`
