---
id: "pred:LEGAL_NAME"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#LEGAL_NAME"]
aliases: ["legal name"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:d15123910b411825cbfdb615dcf2361fa3bfdbad852b235f9911fb80aac53767"
---
# Predicate LEGAL_NAME

| | |
| --- | --- |
| id | `pred:LEGAL_NAME` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EC-02`, `Q-D7-09` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#LEGAL_NAME`
