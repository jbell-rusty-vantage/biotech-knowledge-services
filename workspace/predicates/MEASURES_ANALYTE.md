---
id: "pred:MEASURES_ANALYTE"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURES_ANALYTE"]
aliases: ["measures analyte"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:df14648fc6d0f62eaff46e76c76ab834bd2259f7b8020d88bc03b3ea952e98df"
---
# Predicate MEASURES_ANALYTE

| | |
| --- | --- |
| id | `pred:MEASURES_ANALYTE` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [QualityResult](../nodes/QualityResult.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Constituent](../nodes/Constituent.md), [IngredientMaterial](../nodes/IngredientMaterial.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-19`, `Q-D8-06` |

## Typed edge or Assertion only

A typed edge exists: [MEASURES_ANALYTE](../relationships/MEASURES_ANALYTE.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'MEASURES_ANALYTE'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MEASURES_ANALYTE`
