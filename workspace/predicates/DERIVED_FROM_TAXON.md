---
id: "pred:DERIVED_FROM_TAXON"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DERIVED_FROM_TAXON"]
aliases: ["derived from taxon"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:3c2957a5813cf80067223ec78a186212c00631f4efd49d016b4a246fd1927f78"
---
# Predicate DERIVED_FROM_TAXON

| | |
| --- | --- |
| id | `pred:DERIVED_FROM_TAXON` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| object types | [Taxon](../nodes/Taxon.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-11`, `Q-D1-12`, `Q-D1-14`, `Q-D1-15` |

## Typed edge or Assertion only

A typed edge exists: [DERIVED_FROM_TAXON](../relationships/DERIVED_FROM_TAXON.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DERIVED_FROM_TAXON'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DERIVED_FROM_TAXON`
