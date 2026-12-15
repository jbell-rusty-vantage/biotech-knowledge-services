---
id: "asmt:RETELLING_FIDELITY"
kind: "assessment"
module: null
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/assessments.yaml#RETELLING_FIDELITY"]
aliases: ["retelling fidelity","d10.fidelity.design-label","d10.fidelity.status","d10.fidelity.unit","d8.regulatory-characterization"]
capabilities: ["get","propose:assessment.record"]
cardDigest: "sha256:7bbdf16b4a1473f03c56f4b63d43065bb03e4f394cafb1c6e5aee0ef66fbda5b"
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
