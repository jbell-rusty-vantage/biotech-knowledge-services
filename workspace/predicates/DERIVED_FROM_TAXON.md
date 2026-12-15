---
id: "pred:DERIVED_FROM_TAXON"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DERIVED_FROM_TAXON"]
aliases: ["derived from taxon"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:78ed93769115fdfd5f2bb130a45a1e0b708fa6a104f7cc336fcaa34b32e9ca77"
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
