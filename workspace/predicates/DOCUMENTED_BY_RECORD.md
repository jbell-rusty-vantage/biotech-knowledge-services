---
id: "pred:DOCUMENTED_BY_RECORD"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DOCUMENTED_BY_RECORD"]
aliases: ["documented by record"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:12f17ece8e6b4eef9541a7e8b3660b74c3ca851cadf007d796b1e6715c273020"
---
# Predicate DOCUMENTED_BY_RECORD

| | |
| --- | --- |
| id | `pred:DOCUMENTED_BY_RECORD` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-12`, `Q-D13-14`, `Q-D13-22`, `Q-D13-23`, `Q-D13-33` |

## Typed edge or Assertion only

A typed edge exists: [DOCUMENTED_BY_RECORD](../relationships/DOCUMENTED_BY_RECORD.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DOCUMENTED_BY_RECORD'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DOCUMENTED_BY_RECORD`
