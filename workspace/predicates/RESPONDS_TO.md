---
id: "pred:RESPONDS_TO"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RESPONDS_TO"]
aliases: ["responds to"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:9da6d9212cccb7e736ddc3d7db06051cce35d6bf2327ba5205b9d9f5ec55c4f3"
---
# Predicate RESPONDS_TO

| | |
| --- | --- |
| id | `pred:RESPONDS_TO` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | [Event](../nodes/Event.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-22`, `Q-D13-01`, `Q-D13-02`, `Q-D13-03`, `Q-D13-08`, `Q-D13-14`, `Q-D13-15`, `Q-D13-26` |

## Typed edge or Assertion only

A typed edge exists: [RESPONDS_TO](../relationships/RESPONDS_TO.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'RESPONDS_TO'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RESPONDS_TO`
