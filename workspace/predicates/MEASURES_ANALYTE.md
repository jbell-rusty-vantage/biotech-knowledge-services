---
id: "pred:MEASURES_ANALYTE"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURES_ANALYTE"]
aliases: ["measures analyte"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:a926e77d20fa2d9eddc3be3718c03b4ac5e72ff74e86ac8a6e90391333148d86"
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
