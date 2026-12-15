---
id: "pred:STATUS_OF"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#STATUS_OF"]
aliases: ["status of"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:e971c6ab11afb5f444270465b68107441bebcafe8a7bfd217018d322afa2df83"
---
# Predicate STATUS_OF

| | |
| --- | --- |
| id | `pred:STATUS_OF` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [LegalStatus](../nodes/LegalStatus.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [IngredientMaterial](../nodes/IngredientMaterial.md), [Patent](../nodes/Patent.md), [Product](../nodes/Product.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-23`, `CQ-MF-02`, `CQ-PF-04`, `Q-D11-14`, `Q-D8-01`, `Q-D8-12`, `Q-D8-13`, `Q-D8-14`, `Q-D8-18`, `Q-D8-20`, `Q-D8-23` |

## Typed edge or Assertion only

A typed edge exists: [STATUS_OF](../relationships/STATUS_OF.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'STATUS_OF'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#STATUS_OF`
