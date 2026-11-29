---
id: "pred:MAX_DAILY_SUPPLEMENTAL_AMOUNT"
kind: "predicate"
module: null
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MAX_DAILY_SUPPLEMENTAL_AMOUNT"]
aliases: ["max daily supplemental amount"]
capabilities: ["get"]
cardDigest: "sha256:78c4fcf2425894eab2627a829f86c43ba6b312ca82293f02d558f031424db513"
---
# Predicate MAX_DAILY_SUPPLEMENTAL_AMOUNT

| | |
| --- | --- |
| id | `pred:MAX_DAILY_SUPPLEMENTAL_AMOUNT` |
| kind | **retired** |
| route | **alias** |
| status | alias-of:CALCULATED_DAILY_MAX_INTAKE |
| registrar | (none) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

Alias of [CALCULATED_DAILY_MAX_INTAKE](CALCULATED_DAILY_MAX_INTAKE.md): re-key to the target before ingest (`predicateAliases`).

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MAX_DAILY_SUPPLEMENTAL_AMOUNT`
