---
id: "pred:PER_MAX_DAILY_DOSE_AMOUNT"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PER_MAX_DAILY_DOSE_AMOUNT"]
aliases: ["per max daily dose amount"]
capabilities: ["get"]
cardDigest: "sha256:de579176d9a6be65a0425cfccae3b6c638906d665651029f5b094ce97ae74bd2"
---
# Predicate PER_MAX_DAILY_DOSE_AMOUNT

| | |
| --- | --- |
| id | `pred:PER_MAX_DAILY_DOSE_AMOUNT` |
| kind | **retired** |
| route | **alias** |
| status | alias-of:CALCULATED_DAILY_MAX_INTAKE |
| registrar | [D1](../modules/D1.md) |
| subject types | [LabelVersion](../nodes/LabelVersion.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Constituent](../nodes/Constituent.md), [IngredientMaterial](../nodes/IngredientMaterial.md) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-02`, `Q-D1-03`, `Q-D1-05`, `Q-D1-19` |

## Typed edge or Assertion only

Alias of [CALCULATED_DAILY_MAX_INTAKE](CALCULATED_DAILY_MAX_INTAKE.md): re-key to the target before ingest (`predicateAliases`).

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PER_MAX_DAILY_DOSE_AMOUNT`
