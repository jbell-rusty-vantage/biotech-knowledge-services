---
id: "pred:PARENT_TAXON"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PARENT_TAXON"]
aliases: ["parent taxon"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:0e664c36d6257ca8886ef1dbf723bed227b3a0ea8b0cefab4923a5803f7aac69"
---
# Predicate PARENT_TAXON

| | |
| --- | --- |
| id | `pred:PARENT_TAXON` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [Taxon](../nodes/Taxon.md) |
| object types | [Taxon](../nodes/Taxon.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-11`, `Q-D1-14`, `Q-D1-15` |

## Typed edge or Assertion only

A typed edge exists: [PARENT_TAXON](../relationships/PARENT_TAXON.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'PARENT_TAXON'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PARENT_TAXON`
