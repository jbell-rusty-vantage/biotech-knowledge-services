---
id: "pred:REGISTERED_RETROSPECTIVELY"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REGISTERED_RETROSPECTIVELY"]
aliases: ["registered retrospectively"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:1e2c8893ec48b0d602ab298351e3f7b87ad7cf94aab9ae7abfb9e7f21f5ec5d9"
---
# Predicate REGISTERED_RETROSPECTIVELY

| | |
| --- | --- |
| id | `pred:REGISTERED_RETROSPECTIVELY` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Study](../nodes/Study.md) |
| object types | (none) |
| literal forms | `valueBoolean` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueBoolean`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REGISTERED_RETROSPECTIVELY`
