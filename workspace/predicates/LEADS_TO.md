---
id: "pred:LEADS_TO"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#LEADS_TO"]
aliases: ["leads to"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:b5d32e812c4e3199c7895a2cc811e406d2dc22ed244df160a0b4b5e3efaca23f"
---
# Predicate LEADS_TO

| | |
| --- | --- |
| id | `pred:LEADS_TO` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | [Event](../nodes/Event.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-22`, `Q-D13-01`, `Q-D13-02`, `Q-D13-03`, `Q-D13-05`, `Q-D13-06` |

## Typed edge or Assertion only

A typed edge exists: [LEADS_TO](../relationships/LEADS_TO.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'LEADS_TO'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#LEADS_TO`
