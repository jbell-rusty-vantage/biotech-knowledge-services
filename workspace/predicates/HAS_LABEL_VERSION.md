---
id: "pred:HAS_LABEL_VERSION"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_LABEL_VERSION"]
aliases: ["has label version"]
capabilities: ["get","neighbors","propose:state.attach"]
cardDigest: "sha256:fd4469c617b349dc092140f8bfc9a1985c2a0515c5a5d9960681286124502487"
---
# Predicate HAS_LABEL_VERSION

| | |
| --- | --- |
| id | `pred:HAS_LABEL_VERSION` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Package](../nodes/Package.md) |
| object types | [LabelVersion](../nodes/LabelVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-06`, `CQ-AX-17`, `CQ-AX-19`, `CQ-AX-25`, `CQ-ID-02`, `CQ-ID-05`, `CQ-MX-04`, `CQ-PF-01`, `CQ-PF-02`, `CQ-PF-03`, `CQ-PV-04`, `CQ-ST-02`, `Q-D11-11`, `Q-D11-12`, `Q-D11-21`, `Q-D6-01`, `Q-D6-02`, `Q-D6-08`, `Q-D6-09`, `Q-D6-10`, `Q-D6-11`, `Q-D6-12`, `Q-D6-21` |

## Typed edge or Assertion only

A typed edge exists: [HAS_LABEL_VERSION](../relationships/HAS_LABEL_VERSION.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'HAS_LABEL_VERSION'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `state.attach`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_LABEL_VERSION`
