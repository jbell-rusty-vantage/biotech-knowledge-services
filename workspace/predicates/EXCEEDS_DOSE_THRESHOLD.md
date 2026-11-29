---
id: "pred:EXCEEDS_DOSE_THRESHOLD"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#EXCEEDS_DOSE_THRESHOLD"]
aliases: ["exceeds dose threshold"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:44f3d2a05b4f47d2d13d46185bce08e87bd575b5523c0cd3325f6e81f1e5b9a3"
---
# Predicate EXCEEDS_DOSE_THRESHOLD

| | |
| --- | --- |
| id | `pred:EXCEEDS_DOSE_THRESHOLD` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | `valueBoolean` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-03` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueBoolean`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EXCEEDS_DOSE_THRESHOLD`
