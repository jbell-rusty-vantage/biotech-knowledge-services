---
id: "dom:computational-biology"
kind: "domain"
module: null
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:workspace-inputs/domains.yaml#computational-biology"]
aliases: ["computational-biology","computational biology"]
capabilities: ["get","slice"]
cardDigest: "sha256:0bcdc7ade408c6eb02210009399f93ef4f2fa66bd27e8ceca423486e463a2fe9"
---
# Domain: Computational biology, AI models and evaluations

Id `dom:computational-biology` · modules [D14](../modules/D14.md) · 4 node types · 6 internal relationship types · seams to 3 other domains.

The artifact layer of the AI-for-biology economy: model versions (checkpoints, hosted services, agent systems), the data assets they are trained on, benchmark editions and evaluation results, and the bridge from designed molecules to the models that designed them. People, money, deals and events stay in D7 and D13.

## Questions this domain answers

- Which model versions did this organization develop, under which terms per component, with which training-data cutoff?
- Which molecules in this trial were designed with which model, at which stage, and is the stage supported (PR-14)?
- On this benchmark edition, which scores are self-reported and which models' cutoffs postdate the benchmark data?
- Which data assets feed the most models, and which are federated or proprietary?

## Write guidance

The version is the node and the family is familyKey (ID-17). Licence terms, parameter counts, hit rates and compute are literal Assertions with evidence, never fields. DESIGNED_WITH_MODEL needs contributionStage= and a SUPPORT adjudication before it projects; 'AI-designed' wording alone is a Claim. A hosted model's version is never inferred from its URL.

## Start with these types

- [ModelVersion](../nodes/ModelVersion.md) — Purpose: one fixed realization of a computational model used in biology or drug discovery: a released checkpoint (Boltz-2, Evo 2 40B), a reimplementa…
- [DataAssetVersion](../nodes/DataAssetVersion.md) — Purpose: one release or dated snapshot of a dataset or database used as a model input or benchmark source: OpenGenome2, Tahoe-100M, a PDB snapshot, O…
- [BenchmarkVersion](../nodes/BenchmarkVersion.md) — Purpose: one edition of an evaluation with its split and metric definitions: PoseBusters v2, Runs N' Poses, ProteinGym substitutions, the CASP16 liga…
- [EvaluationResult](../nodes/EvaluationResult.md) — Purpose: one reported score of one ModelVersion on one BenchmarkVersion under one metric and subset.

## Node types (4)

| type | module | uid token | summary |
| --- | --- | --- | --- |
| [BenchmarkVersion](../nodes/BenchmarkVersion.md) | D14 | `hu:benchmark-version:` | Purpose: one edition of an evaluation with its split and metric definitions: PoseBusters v2, Runs N' Poses, ProteinGym substitutions, the C… |
| [DataAssetVersion](../nodes/DataAssetVersion.md) | D14 | `hu:data-asset-version:` | Purpose: one release or dated snapshot of a dataset or database used as a model input or benchmark source: OpenGenome2, Tahoe-100M, a PDB s… |
| [EvaluationResult](../nodes/EvaluationResult.md) | D14 | `hu:evaluation-result:` | Purpose: one reported score of one ModelVersion on one BenchmarkVersion under one metric and subset. |
| [ModelVersion](../nodes/ModelVersion.md) | D14 | `hu:model-version:` | Purpose: one fixed realization of a computational model used in biology or drug discovery: a released checkpoint (Boltz-2, Evo 2 40B), a re… |

## Relationship types inside the domain (6)

| type | class | temporal | endpoints |
| --- | --- | --- | --- |
| [BUILT_ON_MODEL](../relationships/BUILT_ON_MODEL.md) | asserted | episode | ModelVersion → ModelVersion |
| [DERIVED_FROM_MODEL](../relationships/DERIVED_FROM_MODEL.md) | asserted | recorded-only | ModelVersion → ModelVersion |
| [EVALUATES_ON](../relationships/EVALUATES_ON.md) | structural | recorded-only | BenchmarkVersion → DataAssetVersion |
| [RESULT_OF_MODEL](../relationships/RESULT_OF_MODEL.md) | asserted | recorded-only | EvaluationResult → ModelVersion |
| [RESULT_ON_BENCHMARK](../relationships/RESULT_ON_BENCHMARK.md) | asserted | recorded-only | EvaluationResult → BenchmarkVersion |
| [TRAINED_ON](../relationships/TRAINED_ON.md) | asserted | recorded-only | ModelVersion → DataAssetVersion |

## Seams to other domains

### → [actors-and-institutions](actors-and-institutions.md) (3)

- [DATA_PROVIDED_BY](../relationships/DATA_PROVIDED_BY.md) · asserted · DataAssetVersion → Organization
- [DEVELOPED_BY](../relationships/DEVELOPED_BY.md) · asserted · ModelVersion → Organization|Person
- [MODEL_DISTRIBUTED_BY](../relationships/MODEL_DISTRIBUTED_BY.md) · asserted · ModelVersion → Organization

### → [exposures-and-interventions](exposures-and-interventions.md) (1)

- [DESIGNED_WITH_MODEL](../relationships/DESIGNED_WITH_MODEL.md) · asserted · ChemicalSubstance|MolecularEntity|Intervention → ModelVersion

### → [substances-and-biology](substances-and-biology.md) (1)

- [DESIGNED_WITH_MODEL](../relationships/DESIGNED_WITH_MODEL.md) · asserted · ChemicalSubstance|MolecularEntity|Intervention → ModelVersion

## Tasks

(none)

## v1 navigation aliases

(none)
