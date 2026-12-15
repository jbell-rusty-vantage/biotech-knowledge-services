---
id: "pred:EXCEEDS_DOSE_THRESHOLD"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#EXCEEDS_DOSE_THRESHOLD"]
aliases: ["exceeds dose threshold"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:cbdfe0d34ac4bb797df039a05722afbb9def5c3b8c8e3303c60dc8aa63d80a0e"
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
