---
id: "pred:MEASURED_DELIVERY_FRACTION"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURED_DELIVERY_FRACTION"]
aliases: ["measured delivery fraction"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:eec4444dc8e59b6528f810dd4f13b5da1a011a53ddb9de182531516c8384555a"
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
