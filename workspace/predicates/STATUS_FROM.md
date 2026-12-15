---
id: "pred:STATUS_FROM"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#STATUS_FROM"]
aliases: ["status from"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:080999d8d654fd3ecd284ceabc1dd31dfcde585e1fa53171e35b59294e6a66c2"
---
# Predicate STATUS_FROM

| | |
| --- | --- |
| id | `pred:STATUS_FROM` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [LegalStatus](../nodes/LegalStatus.md) |
| object types | [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-23`, `CQ-MF-02`, `CQ-PF-04`, `Q-D11-14`, `Q-D8-01`, `Q-D8-12`, `Q-D8-20`, `Q-D8-23` |

## Typed edge or Assertion only

A typed edge exists: [STATUS_FROM](../relationships/STATUS_FROM.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'STATUS_FROM'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#STATUS_FROM`
