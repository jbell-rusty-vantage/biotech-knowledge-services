---
id: "pred:STATUS_OF"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#STATUS_OF"]
aliases: ["status of"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:2e0f8844ab25bec821bf4d8f429e861fd4de4e80f90d2861560aee1a71fe452f"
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
