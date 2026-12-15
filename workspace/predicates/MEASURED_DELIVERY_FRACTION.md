---
id: "pred:MEASURED_DELIVERY_FRACTION"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURED_DELIVERY_FRACTION"]
aliases: ["measured delivery fraction"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:59877e9e8dcc1d4978c0a0cfebcf984d4a83e65d234abfd57463909d7c8e4cfd"
---
# Predicate MEASURED_DELIVERY_FRACTION

| | |
| --- | --- |
| id | `pred:MEASURED_DELIVERY_FRACTION` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [InterventionComponent](../nodes/InterventionComponent.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-02`, `Q-D3-06` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MEASURED_DELIVERY_FRACTION`
