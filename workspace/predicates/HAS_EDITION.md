---
id: "pred:HAS_EDITION"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_EDITION"]
aliases: ["has edition"]
capabilities: ["get","neighbors","propose:state.attach"]
cardDigest: "sha256:790c2ea33221e6fb4280ded4b52daccf6d7b8c2f644613973db78bb5da52eb13"
---
# Predicate HAS_EDITION

| | |
| --- | --- |
| id | `pred:HAS_EDITION` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [Protocol](../nodes/Protocol.md) |
| object types | [ProtocolEdition](../nodes/ProtocolEdition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-PR-01`, `Q-D5-10`, `Q-D5-13`, `Q-D5-24` |

## Typed edge or Assertion only

A typed edge exists: [HAS_EDITION](../relationships/HAS_EDITION.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'HAS_EDITION'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `state.attach`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_EDITION`
