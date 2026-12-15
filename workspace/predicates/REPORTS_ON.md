---
id: "pred:REPORTS_ON"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTS_ON"]
aliases: ["reports on"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:908ef142c9465224237f454ba4c33907d6a48ed37fd22c7cda9f4b69ee3e2260"
---
# Predicate REPORTS_ON

| | |
| --- | --- |
| id | `pred:REPORTS_ON` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Publication](../nodes/Publication.md) |
| object types | [Study](../nodes/Study.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-04`, `CQ-ST-04`, `CQ-ST-07`, `Q-D11-02`, `Q-D3-02`, `Q-D3-03`, `Q-D3-18` |

## Typed edge or Assertion only

A typed edge exists: [REPORTS_ON](../relationships/REPORTS_ON.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'REPORTS_ON'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTS_ON`
