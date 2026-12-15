---
id: "pred:INVESTIGATES"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INVESTIGATES"]
aliases: ["investigates"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:4dc7a80de52cebac6a4154df77a9b90dc70cc8c8e252bf35cc730938bcd4958e"
---
# Predicate INVESTIGATES

| | |
| --- | --- |
| id | `pred:INVESTIGATES` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Study](../nodes/Study.md) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D2-06`, `Q-D3-10` |

## Typed edge or Assertion only

A typed edge exists: [INVESTIGATES](../relationships/INVESTIGATES.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'INVESTIGATES'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INVESTIGATES`
