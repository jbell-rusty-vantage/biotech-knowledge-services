---
id: "asmt:RETELLING_FIDELITY"
kind: "assessment"
module: null
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/assessments.yaml#RETELLING_FIDELITY"]
aliases: ["retelling fidelity","d10.fidelity.design-label","d10.fidelity.status","d10.fidelity.unit","d8.regulatory-characterization"]
capabilities: ["get","propose:assessment.record"]
cardDigest: "sha256:d49587a29307a3dafbd27f57201e8bcfc933bb58ce3fb7e9700640038a9cf0b5"
---
# Assessment kind RETELLING_FIDELITY

An Assessment is a kernel record (`node:Assessment`) that judges its subjects through `ASSESSES` and cites evidence through `HAS_EVIDENCE`; `kind` is **RETELLING_FIDELITY**, `subkind` one of the 4 registered values below. See [Assessment](../nodes/Assessment.md) and [ASSESSES](../relationships/ASSESSES.md).

## Subkinds (4)

| subkind | registrar | status | conclusion codes | facets | admissible subjects | method versions |
| --- | --- | --- | --- | --- | --- | --- |
| `D10.fidelity.design-label` | D10 | registered |  |  | [Publication](../nodes/Publication.md) | bl-fidelity/design-label@0 (fixture) |
| `D10.fidelity.status` | D10 | registered |  |  | [Claim](../nodes/Claim.md) | bl-fidelity/status@0 (fixture) |
| `D10.fidelity.unit` | D10 | registered |  |  | [Claim](../nodes/Claim.md) | bl-fidelity/unit@1 (fixture; adversarial-review stage: compares against the sam… |
| `D8.regulatory-characterization` | D8 | registered |  |  |  |  |

## Admissible subjects across subkinds

[Claim](../nodes/Claim.md), [Publication](../nodes/Publication.md)

## Source definition

- `release:vocabularies/assessments.yaml#RETELLING_FIDELITY`
