---
id: "pred:NAMES_RESPONSIBLE_PARTY"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#NAMES_RESPONSIBLE_PARTY"]
aliases: ["names responsible party"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:41407ab1a9edde79c38ef5e0b4e46f0eb94c36e1e2dd3f6ab8f1a17522722f02"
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
