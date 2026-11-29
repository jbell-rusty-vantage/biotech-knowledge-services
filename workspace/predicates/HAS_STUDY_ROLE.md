---
id: "pred:HAS_STUDY_ROLE"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_STUDY_ROLE"]
aliases: ["has study role"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:0b595fcd7afa1c7d7342bbc848657758c3571780a85afb3ca763fa2f68b9cb53"
---
# Predicate HAS_STUDY_ROLE

| | |
| --- | --- |
| id | `pred:HAS_STUDY_ROLE` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Study](../nodes/Study.md) |
| object types | [Award](../nodes/Award.md), [Organization](../nodes/Organization.md), [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-22`, `Q-D11-08`, `Q-D13-01`, `Q-D13-02`, `Q-D13-03`, `Q-D3-02`, `Q-D3-08`, `Q-D3-09`, `Q-D3-10`, `Q-K-04`, `Q-K-07` |

## Typed edge or Assertion only

A typed edge exists: [HAS_STUDY_ROLE](../relationships/HAS_STUDY_ROLE.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'HAS_STUDY_ROLE'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_STUDY_ROLE`
