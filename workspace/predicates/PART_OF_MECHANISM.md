---
id: "pred:PART_OF_MECHANISM"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PART_OF_MECHANISM"]
aliases: ["part of mechanism"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:81415f9e49cc3abfd3f64e42e326203f70bde7f2e8ab4dd7a6df57f8cc608429"
---
# Predicate PART_OF_MECHANISM

| | |
| --- | --- |
| id | `pred:PART_OF_MECHANISM` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [Mechanism](../nodes/Mechanism.md) |
| object types | [Mechanism](../nodes/Mechanism.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D2-02`, `Q-D2-12`, `Q-D2-14`, `Q-D2-26` |

## Typed edge or Assertion only

A typed edge exists: [PART_OF_MECHANISM](../relationships/PART_OF_MECHANISM.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'PART_OF_MECHANISM'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PART_OF_MECHANISM`
