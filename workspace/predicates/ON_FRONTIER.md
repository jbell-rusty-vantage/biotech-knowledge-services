---
id: "pred:ON_FRONTIER"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ON_FRONTIER"]
aliases: ["on frontier"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:c5a1ea92d20514aaec7dd55371bfdb9e19c931aa405c59fb427e788adbb6060b"
---
# Predicate ON_FRONTIER

| | |
| --- | --- |
| id | `pred:ON_FRONTIER` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md), [Study](../nodes/Study.md) |
| object types | [Frontier](../nodes/Frontier.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-20`, `Q-D10-22`, `Q-D13-01`, `Q-D13-02`, `Q-D13-03`, `Q-D13-04`, `Q-D13-08`, `Q-D13-09`, `Q-D13-16`, `Q-D13-23`, `Q-D13-28`, `Q-D13-29`, `Q-D3-10`, `Q-D9-18` |

## Typed edge or Assertion only

A typed edge exists: [ON_FRONTIER](../relationships/ON_FRONTIER.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'ON_FRONTIER'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ON_FRONTIER`
