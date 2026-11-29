---
id: "pred:LEADS_TO"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#LEADS_TO"]
aliases: ["leads to"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:9c7983bed2d70f11c8aef3d36919964f2e6f76800808f216d053329bbf29084d"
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
