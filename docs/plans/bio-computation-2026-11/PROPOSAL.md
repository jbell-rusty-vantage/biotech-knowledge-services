# Bio-computation and AI models in the biotech graph: schema proposal

Status: **accepted 2026-11-23** (John approved the proposal with recommendations BC-D1..BC-D8). **P1 is implemented and pinned** as `biotech-schema-v2.3.0` (decision R-BC1 in `schema/source/biotech-schema-v2.3.0/decisions/DECISIONS.md`); it is installed on the biotech graph (Aura `8032ec07`) on 2026-11-23 by `scripts/graph-restamp.mjs` (graph-only re-stamp from v2.2.0 after a backup export; John's decision), served by the executor at `https://bks-executor.vercel.app` (`scripts/build-vercel-executor.mjs`); writes go only through `scripts/apply-approved-batch.mjs` with John's batch approval, and P2 (section 8) is not started. Section 3.5, the Patent extension, the D8 kinds and the frontier remain P2. It targets the next additive release after `biotech-schema-v2.2.0` and is written against the rules of that release: [identity](../../../workspace/rules/identity-rules.md#identity-rules), [ingestion](../../../workspace/rules/ingestion-rules.md#ingestion-rules-enforced-by-the-planner), [temporal](../../../workspace/rules/temporal-rules.md#temporal-rules), [evidence path](../../../workspace/rules/evidence-path.md#evidence-path), [projection](../../../workspace/rules/projection-rules.md#projection-rules) and the [vocabularies](../../../workspace/vocabularies/INDEX.md#vocabularies).

Research basis: a web research pass on 2026-11-23 (sources inline in section 9). Facts marked *unverified* there were not confirmed live and must be captured with evidence before they enter the graph.

## Contents

1. [What the domain needs](#need)
2. [Design stance](#stance)
3. [Module D14 node types](#nodes)
4. [Relationships and predicates](#edges)
5. [Changes to existing modules](#existing)
6. [Rules: identity, temporal, projection, forbidden implications](#rules)
7. [Competency questions](#questions)
8. [Phasing, release and transfer](#phasing)
9. [Research findings that shaped this](#research)
10. [Decisions for John](#decisions)

<a id="need"></a>
## 1. What the domain needs

The AI-for-biology economy is a set of *artifacts* (models, checkpoints, datasets, compute systems), *terms* (licences that differ per component), *evaluations* (scores under a benchmark edition and split) and *business claims* ("AI-discovered", hit rates, deal values, valuations). Headlines blur all four. The graph's job for economic narrative and investment analysis is to keep them apart and dated:

- Who built which model, on what data and compute, under which terms, and what it was later built into (a molecule, a device, an agent system, a pharma platform).
- How models compare, under which benchmark edition, split and training-data cutoff, and who reported the score.
- Which molecules in the clinic had computational design at which stage, with the claim and the evidence kept separate.
- Money and control: financings, partnerships with upfront/milestone structure, compute deals, acquisitions, discontinuations.

Most of this already has a home. Organization, Person, Award (D7), Event with roles, financing and partnership (D13), Patent and RegulatoryRecord (D8), Publication and Study (D3), ChemicalSubstance (D1), MolecularEntity (D2) and AlgorithmVersion/Device (D4) cover the actors, money, trials and AI medical devices. What is missing is the artifact layer.

<a id="stance"></a>
## 2. Design stance

1. **One new module, D14, for artifacts only.** Five node types, kernel unchanged. Everything about people, money, events, trials and regulation reuses D3/D7/D8/D13.
2. **Follow the D4 AlgorithmVersion precedent** ([ID-10](../../../workspace/rules/identity-rules.md#identity-rules)): the version is the node; the family is a property (`familyKey`), not a node. Boltz-1 and Boltz-2 are two ModelVersions with `familyKey: boltz`. A vendor-hosted copy is distinct until an EQUIVALENCE Assessment says otherwise.
3. **Claims are Assertions, never fields.** Hit rates, "AI-designed", parameter counts, petaflops, licence terms, business model and valuations are literal or relationship Assertions with an asserter and a SourceLocator. The asserter is what separates self-reported from third-party: no `reporterType` field is stored.
4. **Typed edges only where a question traverses.** Everything else is an assertion-only predicate (one registry row, no SDL field), as [DEVELOPS_THERAPY_TARGETING](../../../workspace/predicates/DEVELOPS_THERAPY_TARGETING.md#predicate-develops_therapy_targeting) already is.
5. **Drift is first-class.** Licences, hosted-model identity, benchmark metric definitions and regulatory applicability dates all change. Each gets either a new version node or a valid-time Assertion, never an overwritten field.

<a id="nodes"></a>
## 3. Module D14 node types

All implement `Entity & Subjectable`, `@mutation(operations: [])` (the executor is the only writer) and the kernel provenance archetype (WAS_GENERATED_BY; node facts read as facts are FIELD Assertions, R-14).

### 3.1 ModelVersion (uid token `model-version`)

One fixed realization of a computational model: a released checkpoint (Boltz-2, Evo 2 40B), a reimplementation (OpenFold3 of AlphaFold 3), a hosted service pinned by observation date (AlphaFold Server, a company API), or an agent system (Kosmos, Biomni).

| field | type | note |
| --- | --- | --- |
| `modelFamily` / `familyKey` | String! | as written / normalized slug (`alphafold`, `esm`, `evo`) |
| `artifactKind` | ModelArtifactKind! | `WEIGHTS_RELEASE`, `HOSTED_SERVICE`, `AGENT_SYSTEM`, `PIPELINE`, `INTERNAL_ONLY` |
| `versionLabel` | String | `2`, `40B`, `v1.1`, `Preview 2` |
| `versionBasis` | AlgorithmVersionBasis! | reused D4 enum: label, publication, change date, `CHANGE_EVENT_UNLABELED`, retrieval date |
| `versionPinnedAt` | Date | source-stated release or change date (payload) |
| `inputModalities` / `outputModalities` | [BioModality!] | kept separate because most models are cross-modal |
| `tasks` | [ModelTask!] | many-valued |
| `architectureFamily` | ArchitectureFamily | coarse; exact text in `architectureText` |
| `parameterCountStated` | Float | payload copy of the PARAMETER_COUNT Assertion; the basis (with/without embeddings, ensemble) stays on the Assertion |
| `trainingDataCutoff` / `trainingDataCutoffPrecision` | Date / TimePrecision | first-class for leakage analysis (AF3, Chai-1, Boltz-1 2021-09-30; Boltz-2 2023-06-01) |
| `weightsAccess` | WeightsAccess | latest observed; history is TERMS_STATED Assertions |
| `notReported` | [ModelField!] | PR-05 checked-and-not-reported (`PARAMETER_COUNT`, `TRAINING_DATA`, `TRAINING_COMPUTE`, `CUTOFF`, `WEIGHTS_TERMS`, …) |

### 3.2 DataAssetVersion (uid token `data-asset-version`)

One release or dated snapshot of a dataset or database: OpenGenome2, Tahoe-100M, a PDB snapshot, the AISB private structure pool (recorded as proprietary, contents never captured).

Fields: `datasetFamily` / `datasetKey`, `assetKind` (DataAssetKind: `SEQUENCE_CORPUS`, `STRUCTURE_SET`, `SINGLE_CELL_ATLAS`, `PERTURBATION_SCREEN`, `ASSAY_SET`, `IMAGE_SET`, `CLINICAL_COHORT`, `LITERATURE_CORPUS`, `OTHER`), `modalities`, `versionLabel`, `snapshotAt`, `recordCountStated` with `recordUnitText`, `accessMode` (DataAccessMode: `PUBLIC_OPEN`, `PUBLIC_RESTRICTED`, `CONSORTIUM_FEDERATED`, `PROPRIETARY_LICENSED`, `PROPRIETARY_INTERNAL`), `notReported`.

### 3.3 BenchmarkVersion (uid token `benchmark-version`)

One edition of an evaluation with its metric definitions and split: PoseBusters v2, Runs N' Poses, ProteinGym (DMS substitutions), CASP16 ligand category, Virtual Cell Challenge 2025 and 2026 (separate versions, because the 2026 metrics were revised), BixBench and BixBench3.

Fields: `benchmarkFamily` / `benchmarkKey`, `benchmarkKind` (`STATIC_BENCHMARK`, `CHALLENGE_EDITION`, `LEADERBOARD_SNAPSHOT`, `PROSPECTIVE_WET_LAB`), `editionLabel`, `splitKind` (SplitKind: `RANDOM`, `TIME`, `SEQUENCE_IDENTITY`, `SCAFFOLD`, `SIMILARITY_BINNED`, `HELD_OUT_PRIVATE`, `PROSPECTIVE`), `metricKeys` (keys into a versioned metric table, see PR-12), `splitDefinitionDigest`, `taskText`.

### 3.4 EvaluationResult (uid token `evaluation-result`)

One reported score of one ModelVersion on one BenchmarkVersion under one metric. Insert-only, mirroring D4 ReferenceIntervalVersion.

Fields: `metricKey`, `value`, `unitCode`, `dispersionKind` and bounds (reused D3 DispersionKind), `higherIsBetter`, `subsetText`, `payloadHash`. Who reported it is the Assertion's asserter.

### 3.5 ComputeSystem (uid token `compute-system`), phase 2

A named, operated compute installation or allocation: LillyPod (DGX SuperPOD B300, 1,016 GPUs), Recursion BioHive-2, a DGX Cloud allocation. Fields: `systemKind` (`ON_PREMISES_CLUSTER`, `CLOUD_ALLOCATION`, `NATIONAL_FACILITY`), `acceleratorModelText`, `acceleratorCountStated`, `locationText`, `onlineAt`. Vendor performance figures are PEAK_COMPUTE_STATED Assertions with a `precision=` qualifier, never a field.

### Deliberately not node types

| candidate | where it lives instead |
| --- | --- |
| ModelFamily, Checkpoint | `familyKey` plus one ModelVersion per distinct weights (ID-17) |
| Deal, DealTerm, FinancingRound, M&A | D13 Event (`PARTNERSHIP`, `FINANCING`, `ACQUISITION`) with INVOLVES roles and DEAL_AMOUNT / FINANCING_AMOUNT literals |
| Challenge, Prize | BenchmarkVersion `CHALLENGE_EDITION` plus D13 Event `AWARD` |
| AIContributionClaim | the DESIGNED_WITH_MODEL Assertion plus an `AI_CONTRIBUTION` Assessment |
| RegulatoryDocument, PolicyGuidance | D8 RegulatoryRecord with new kinds (section 5) and REVISES-style supersession |
| DataAccessAgreement | D13 Event `PARTNERSHIP`, or D7 Award `IN_KIND` for data-for-access deals |
| Team, Submission | EvaluationResult with the submitting Organization as asserter |

<a id="edges"></a>
## 4. Relationships and predicates

### 4.1 Typed edges (D14-owned)

| edge | from → to | class / temporal | why typed |
| --- | --- | --- | --- |
| `DEVELOPED_BY` | ModelVersion → Organization, Person | asserted, recorded-only; qualifier `developerRole=` (`LEAD`, `CO_DEVELOPER`, `FUNDER_NAMED`) | who builds what: the spine of every narrative question |
| `DERIVED_FROM_MODEL` | ModelVersion → ModelVersion | asserted, recorded-only; `derivationKind=` (`FINE_TUNE`, `DISTILLATION`, `SUCCESSOR`, `REIMPLEMENTATION`, `QUANTIZATION`, `FEDERATED_FINE_TUNE`) | lineage (OpenFold3 → AISB federated OpenFold3) |
| `BUILT_ON_MODEL` | ModelVersion (agent system) → ModelVersion | asserted, **episode** | agents swap their base LLM silently |
| `TRAINED_ON` | ModelVersion → DataAssetVersion | asserted, recorded-only; `dataRole=` (`PRETRAINING`, `FINE_TUNING`, `DISTILLATION_SOURCE`), `contributionMode=` (`DIRECT`, `FEDERATED`) | data as economic input |
| `DATA_PROVIDED_BY` | DataAssetVersion → Organization | asserted, recorded-only; `providerRole=` (`STEWARD`, `CONTRIBUTOR`, `GENERATOR`) | data moats and consortia |
| `MODEL_DISTRIBUTED_BY` | ModelVersion → Organization | asserted, **episode** | BioNeMo, TuneLab and HF listings start and end |
| `EVALUATES_ON` | BenchmarkVersion → DataAssetVersion | structural | composition of the benchmark |
| `RESULT_OF_MODEL` / `RESULT_ON_BENCHMARK` | EvaluationResult → ModelVersion / BenchmarkVersion | asserted, recorded-only (R-26: links independently identified records) | comparisons |
| `DESIGNED_WITH_MODEL` | ChemicalSubstance, MolecularEntity, Intervention → ModelVersion | asserted, recorded-only, **projectionGate SUPPORT**, required `contributionStage=` | the "AI in the clinic" bridge (PR-14) |
| `COMPUTE_OPERATED_BY` | ComputeSystem → Organization | asserted, episode | phase 2 |

### 4.2 Assertion-only predicates (registry rows, no SDL field)

| predicate | subject → object | route |
| --- | --- | --- |
| `USES_MODEL` | Organization → ModelVersion | assertion-only (a weaker claim than DESIGNED_WITH_MODEL) |
| `TRAINED_WITH_COMPUTE` | ModelVersion → ComputeSystem | assertion-only |
| `IMPLEMENTS_MODEL` | AlgorithmVersion, Device (D4) → ModelVersion | assertion-only (AI medical devices) |
| `ORGANIZES_BENCHMARK` | Organization → BenchmarkVersion | assertion-only (makes "challenge organizer" derivable) |
| `TERMS_STATED` | ModelVersion, DataAssetVersion | literal, valid time; `component=` (`CODE`, `WEIGHTS`, `DATA`, `OUTPUTS`, `SERVICE`), `termsClass=` (`PUBLIC_DOMAIN`, `PERMISSIVE`, `COPYLEFT`, `NON_COMMERCIAL`, `CUSTOM_RESTRICTED`, `PROPRIETARY`) |
| `PARAMETER_COUNT` | ModelVersion | literal; `countBasis:` text |
| `TRAINING_COMPUTE_STATED`, `PEAK_COMPUTE_STATED`, `ACCELERATOR_COUNT` | ModelVersion, ComputeSystem | literal; `precision=` |
| `BIOSAFETY_MEASURE_STATED` | ModelVersion, DataAssetVersion | literal (Evo 2's exclusion of eukaryotic viruses, gated release) |
| `HIT_RATE_CLAIMED` | ModelVersion, Organization | literal; `assayKind=`, `targetCount:`, `denominatorText:`, `thresholdText:` |
| `BUSINESS_MODEL_STATED` | Organization | literal, valid time, many-valued (`PIPELINE`, `PLATFORM_PARTNERING`, `TOOLS_OR_API`, `FEDERATED_DATA_NETWORK`, `MODEL_LICENSING`, `AUTONOMOUS_LAB`, `VENTURE_CREATION`) |
| `VALUATION_AMOUNT` | Organization | literal, valid time; `valuationBasis=` (`PRICED_POST`, `PRICED_PRE`, `SECONDARY_MARKET`, `REPORTED_IN_TALKS`, `COMPANY_CLAIMED`) |
| `DEAL_AMOUNT` | Event | literal; reuses the D13 `amountKind=` code list with new values `UPFRONT`, `MILESTONES_MAX`, `EQUITY_INVESTMENT`, `RESEARCH_FUNDING`, `ROYALTY_TERMS_TEXT` |
| `CONTEXT_OF_USE_STATED` | RegulatoryRecord | literal (FDA credibility framework) |

Existing predicates reused: `STATED_REASON` (why a program stopped), `FIRST_OF_KIND_CLAIM`, `DEVELOPS_THERAPY_TARGETING`, `HOLDS_STAKE`, `RECEIVES_VALUE_FROM`, `FUNDED_BY`, `HOLDS_ROLE`, `ORGANIZATION_RENAMED`.

### 4.3 New assessment kind

`AI_CONTRIBUTION`: judges, for one DESIGNED_WITH_MODEL Assertion, whether the located evidence supports the stated stage. It is the SUPPORT gate for PR-14. Everything else reuses COMPARABILITY (benchmark results), EQUIVALENCE (mirrors and re-hosts) and SOURCE_AUTHORITY (press release vs preprint vs regulator).

<a id="existing"></a>
## 5. Changes to existing modules (all additive enum values or type-list extensions)

| module | change |
| --- | --- |
| K identifier schemes | requested (disabled until a capture route is exercised, ID-02): `HUGGINGFACE_REPO` (issuer huggingface.co, `owner/name`, revision kept on the Source), `GITHUB_REPO` (lowercase), `ARXIV` (versionless id; the version stays on the Source), `SWHID`, `BIOIMAGE_IO`, `CELLXGENE_COLLECTION`, `FR_DOCUMENT`, `FDA_DE_NOVO`, `FDA_PMA`, `SEQUENCE_DIGEST` (BellLabs-issued sha256 of a canonical uppercase IUPAC sequence) |
| D7 OrganizationKind | `TECHNOLOGY_OR_AI_DEVELOPER`, `COMPUTE_OR_CLOUD_PROVIDER` (business model stays an Assertion, never a kind: INV-009) |
| D13 EventKind | `MODEL_RELEASE`, `DATA_RELEASE`, `COMPUTE_SYSTEM_ONLINE` |
| D13 EventRole | `LICENSOR`, `LICENSEE`, `COMPUTE_PROVIDER`, `DATA_CONTRIBUTOR`, `MODEL_PROVIDER` |
| D13 frontiers | a level-1 theme `frontier:ai-native-discovery` with children `ai-designed-molecules-in-clinic`, `de-novo-biologics-design`, `virtual-cell-models`, `autonomous-science-agents`, `genomic-language-models` (see decision BC-D5) |
| D8 RegulatoryRecordKind | `GUIDANCE_DOCUMENT`, `REFLECTION_PAPER`, `PRINCIPLES_STATEMENT`, `EXECUTIVE_ORDER`, `LEGISLATIVE_ACT`, `CHANGE_CONTROL_PLAN` (PCCP) |
| D2 MolecularEntityKind | `DESIGNED_PROTEIN` (no UniProt accession; identity by SEQUENCE_DIGEST) |
| D8 Patent `CONCERNS` | object types extended to MolecularEntity (designed proteins); phase 2 |
| kernel AssessmentKind | `AI_CONTRIBUTION` |

<a id="rules"></a>
## 6. Rules

### 6.1 Identity (continues ID-01..ID-16)

| id | rule |
| --- | --- |
| ID-17 | ModelVersion identity is (familyKey, artifactKind, issuer, versionLabel) when a label exists, else (familyKey, artifactKind, issuer, versionPinnedAt) with versionBasis saying why. Distinct weights are a distinct version. A mirror or re-host of the same weights (HF mirror, NIM container) stays distinct until an EQUIVALENCE Assessment merges it (as ID-10). A hosted endpoint's version is never inferred from its URL: an evidenced silent change mints a new version with `CHANGE_EVENT_UNLABELED`. |
| ID-18 | Terms attach to one version and one component (code, weights, data, outputs, service) as dated TERMS_STATED Assertions; never to a family, and never inherited along DERIVED_FROM_MODEL. |
| ID-19 | DataAssetVersion identity is (datasetKey, versionLabel), or (datasetKey, snapshotAt) for living databases. One DOI per version (Zenodo practice). A federated contribution never mints a data asset with captured contents. |
| ID-20 | BenchmarkVersion identity is (benchmarkKey, editionLabel, splitDefinitionDigest). Changed metric definitions or splits mint a new version (VCC 2025 vs 2026). |
| ID-21 | EvaluationResult payloadHash covers (model version uid, benchmark version uid, metricKey, subset, value, unit). The reporter is the asserter, not a field. Two reporters of the same number are two Assertions on one result. |
| ID-22 | A program code name (ISM001-055) resolves to its ChemicalSubstance through kernel RESOLUTION with time-aware aliases (as ID-15). A designed protein without a registry accession is identified by SEQUENCE_DIGEST. |

### 6.2 Temporal

- TM-03 applies to Hugging Face and GitHub metadata: fetched time is never content time. Card metadata drifts, so a capture keeps its commit SHA.
- Episode edges: `BUILT_ON_MODEL`, `MODEL_DISTRIBUTED_BY` and `COMPUTE_OPERATED_BY`. Valid-time literals: `TERMS_STATED`, `BUSINESS_MODEL_STATED`, `VALUATION_AMOUNT`. Everything else is recorded-only.
- Regulatory applicability dates that legislation amends (EU AI Act Annex I and III moved by Regulation (EU) 2026/1744) are separate dated Assertions on each RegulatoryRecord, linked by REVISES. They are never a fixed field (TM-02).

### 6.3 Projection (continues PR-01..PR-11)

| id | rule |
| --- | --- |
| PR-12 | Evaluation metric definitions are a versioned table (`eval-metrics.yaml`: key, definition, direction, unit), not nodes (as PR-06/PR-07). Results compare only within one BenchmarkVersion. A cross-model ranking is "comparable" only through a COMPARABILITY Assessment that considers each model's `trainingDataCutoff` against the benchmark's data dates (leakage). |
| PR-13 | Compute figures keep precision and basis. Figures of different precision are never summed or ranked together, and a vendor figure carries SOURCE_AUTHORITY context. |
| PR-14 | "AI-discovered", "AI-designed" and similar phrasing is recorded as a Claim (FIRST_OF_KIND_CLAIM / assertion text). A DESIGNED_WITH_MODEL edge is projected only from an Assertion naming a `contributionStage` (`TARGET_IDENTIFICATION`, `HIT_FINDING`, `LEAD_OPTIMIZATION`, `DE_NOVO_GENERATION`, `STRUCTURE_PREDICTION`, `PROPERTY_PREDICTION`, `INDICATION_SELECTION`, `PATIENT_STRATIFICATION`, `TRIAL_DESIGN`) with a SUPPORT adjudication or an AI_CONTRIBUTION assessment. Each stage is its own Assertion. |
| PR-15 | A deal's headline value is never stored. Totals are computed at query time from DEAL_AMOUNT components with their amountKind, and contingent amounts are reported separately from upfront. |

### 6.4 Forbidden implications (continues the 8 in the ingestion rules)

- `DESIGNED_WITH_MODEL` ⇏ `HAS_APPROVED_INDICATION`, or any efficacy predicate: computational origin is never evidence of benefit.
- Event `PARTNERSHIP` INVOLVES ⇏ `DESIGNED_WITH_MODEL` or `USES_MODEL`: a deal with an AI company says nothing about how a molecule was found.
- `HOLDS_STAKE` (NVIDIA in a biotech) ⇏ `DEVELOPED_BY` or `COMPUTE_OPERATED_BY`: investor, compute supplier, co-developer and distributor are distinct roles.
- `DATA_PROVIDED_BY` ⇏ `DEVELOPED_BY`: contributing data to a federated model is not building it.
- `TRAINED_ON` ⇏ `TERMS_STATED` of the data: training use does not establish a licence.
- `DERIVED_FROM_MODEL` ⇏ the parent's `TERMS_STATED` (ID-18).
- `RESULT_OF_MODEL` on an in-silico benchmark ⇏ `HIT_RATE_CLAIMED`, or any wet-lab or clinical result.
- `USES_MODEL` ⇏ `DESIGNED_WITH_MODEL`.

<a id="questions"></a>
## 7. Competency questions (Q-D14-nn, for the query catalog)

1. Which ModelVersions did an organization develop, with lineage, terms per component and training-data cutoff, as of a date?
2. Which molecules in a clinical Study have DESIGNED_WITH_MODEL support, at which stage, and from which model and developer?
3. For one family (AlphaFold, ESM, Boltz), what is the version lineage, including reimplementations and federated fine-tunes, and who contributed data to each?
4. On one BenchmarkVersion, which models score best, which scores are self-reported versus third-party, and which models' cutoffs postdate the benchmark data?
5. Which datasets are inputs to the most models, and which are proprietary or consortium-federated?
6. Which organizations play more than one role toward the same company (investor plus compute supplier plus co-developer)?
7. Financing and valuation history for AI-native biotechs, separated by valuation basis.
8. For partnerships between pharma and AI companies: upfront versus contingent amounts, target counts, and later program status.
9. Which AI-linked programs were discontinued, and with what stated reasons?
10. Which agent systems are built on which base models, and since when?
11. Which AI-enabled devices (D4 Device and FDA records) implement which models, and under which change-control plans?
12. Which models changed their weights terms over time (for example to non-commercial or gated)?
13. Which events on the `ai-native-discovery` frontier led to responses by sponsors, investors or regulators (LEADS_TO / RESPONDS_TO)?
14. What biosafety measures are stated for generative sequence models, and by whom?
15. For an AI Engineer lookup: which biotech ModelVersions share a HUGGINGFACE_REPO, GITHUB_REPO or ARXIV identifier with a record it holds? This is a read-only join on shared identifiers; nothing writes across planes.

<a id="phasing"></a>
## 8. Phasing, release and transfer

| phase | content | release |
| --- | --- | --- |
| P0 | this proposal and decisions BC-D1..BC-D8 | none |
| P1 | D14 core: ModelVersion, DataAssetVersion, BenchmarkVersion, EvaluationResult; the section 5 enum values; identifier schemes as requested; predicates and qualifiers registered; `eval-metrics.yaml`; Q-D14 templates | `biotech-schema-v2.3.0`, minor-additive if the compatibility rule accepts new labels as additive (to confirm in `schema/source/README.md`) |
| P1 seed | about 20 models (AlphaFold 2/3 and Server, OpenFold3, Boltz-1/2, Chai-1/2, Protenix, ESM2/ESM3/ESM C, Evo 2, RFdiffusion, ProteinMPNN, scGPT, Geneformer, Biomni, Kosmos); PoseBusters, Runs N' Poses and VCC 2025/2026; Isomorphic, Lila, Chai and Xaira financings; the Isomorphic–Lilly and Isomorphic–Novartis deals; rentosertib (GENESIS-IPF) with its D3 Study; the Recursion program discontinuations | ingestion missions; Alexandria providers exist for ClinicalTrials.gov, FDA, Hugging Face, RCSB, AlphaFold DB, ChEMBL, USPTO and SEC |
| P2 | ComputeSystem, COMPUTE_OPERATED_BY, Patent CONCERNS extension, regulatory record kinds, the frontier | v2.4.0 |

Process (repository rules): copy the pinned source to `schema/source/biotech-schema-v2.3.0/`, author `sdl/modules/D14.graphql` and the register and vocabulary rows, generate and verify through `scripts/release/*.mjs`, pin, run `pnpm workspace:build` and `pnpm workspace:verify`, then install DDL on a disposable Aura first. Writers require an exact release digest, so the live marker is re-stamped at install.

Transfer: before any install on the live biotech graph, take the logical JSONL export keyed by `uid` and release digest, and an Aura snapshot. Captures and intents stay outside the graph so everything can be replayed. The graph holds little data today, so P1 is the cheapest point to make these changes.

<a id="research"></a>
## 9. Research findings that shaped this

- **Terms differ per component.** AlphaFold 3 has open code but non-commercial, form-gated weights (WEIGHTS_TERMS_OF_USE in the google-deepmind/alphafold3 repo), and AlphaFold Server is non-commercial. Boltz-2 is MIT for code and weights (github.com/jwohlwend/boltz; bioRxiv 10.1101/2025.06.14.659707). Evo 2 is fully open. This is the basis for ID-18 and `TERMS_STATED component=`.
- **Leakage is measured.** Runs N' Poses (Nature Structural & Molecular Biology 2026, s41594-026-01797-5) shows co-folding accuracy tracks training-set similarity, and most PoseBusters complexes resemble training data. This is the basis for `trainingDataCutoff` and PR-12.
- **Benchmark editions are not comparable.** The Arc Virtual Cell Challenge revised its metrics between 2025 and 2026 (arcinstitute.org wrap-ups). LAB-Bench was succeeded by LABBench2, and BixBench by BixBench3. This is the basis for ID-20.
- **Hit rates move between versions of a claim.** Chai-2 reported 16% de novo antibody hits in its preprint; a later secondary source quotes about 20%. This is the basis for HIT_RATE_CLAIMED as a literal with denominator and assay qualifiers.
- **Data moats are federated.** Federated OpenFold3 in the Apheris AISB network used 20,000+ private pharma structures without moving data, and Lilly TuneLab runs on NVIDIA FLARE. This is the basis for `contributionMode=FEDERATED` and for not capturing contents (ID-19).
- **Compute is a narrative of its own.** LillyPod (1,016 Blackwell Ultra GPUs; vendor "9,000+ PF", precision unstated, live 2026-02-25), the NVIDIA–Lilly co-innovation lab (up to $1B over 5 years), and NVentures leading Lila's Series A extension. This is the basis for PR-13 and the role-separation forbidden implications.
- **Deal and valuation structure.** The Isomorphic–Lilly deal was $45M upfront plus up to $1.7B in milestones, and Isomorphic–Novartis $37.5M upfront plus up to $1.2B. Isomorphic announced a $5B Series C on 2026-11-17. Lila's reported $8.5B round is in talks, and Xaira's $2.7B is a secondary-market mark. This is the basis for PR-15 and `valuationBasis=`.
- **AI in the clinic.** Rentosertib's Phase 2a (Nature Medicine 2025, PMID 40461817) had safety as its primary endpoint and FVC as a secondary. Recursion stopped four programs. This is the basis for PR-14, `contributionStage` and reusing PROGRAM_DISCONTINUATION.
- **Regulation drifts.** The FDA's January 2025 draft guidance (credibility framework tied to context of use) is reportedly still draft (*unverified*). FDA and EMA published joint good-AI-practice principles on 2026-01-14. The FDA's AI-enabled device list has 1,600+ entries with submission numbers. The USPTO rescinded its February 2024 AI-inventorship guidance on 2025-11-28. The EU AI Act deadlines were moved by Regulation (EU) 2026/1744. This is the basis for the RegulatoryRecord kinds and the dated-applicability rule.
- **Identifier drift.** Papers with Code shut down in July 2025, so it is not a scheme. Hugging Face repo plus commit, GitHub repo plus tag, DOI per Zenodo version and versioned arXiv ids are the stable keys.
- **Not verified live:** Iambic IAM1363 status, finalization of the FDA drug-AI guidance, current ESM3 / ESM C licence terms, current CASP16 / ProteinGym / Polaris / TDC leaderboards, and the replacement OSTP synthesis-screening framework.

<a id="decisions"></a>
## 10. Decisions for John

| id | question | recommendation |
| --- | --- | --- |
| BC-D1 | One module D14, or two (D14 models and evaluation, D15 data and compute)? | one module; split only if it grows past roughly 8 types |
| BC-D2 | Scope of ModelVersion: bio-relevant models only, with general LLMs (base models of agents) as minimal records joined to AI Engineer by shared identifiers? | yes; AI Engineer stays the authority for general model records, and the biotech graph never writes to its plane |
| BC-D3 | `familyKey` property (D4 precedent) or a ModelFamily node? | property; add a node later only if family-level facts need evidence |
| BC-D4 | Gate DESIGNED_WITH_MODEL on SUPPORT (PR-14), or project it from any current Assertion? | gate it: it is the claim most exposed to hype |
| BC-D5 | Frontier anchors are keyed to Mechanism ids (PR-09), but technology frontiers have no mechanism. Allow ModelTask anchors, or keep AI frontiers as Report views? | extend PR-09 with a technology anchor type |
| BC-D6 | Regulatory guidance and legislation as D8 RegulatoryRecord kinds, or a separate policy type? | D8 kinds (P2) |
| BC-D7 | Release as v2.3.0 additive, or fold into a v3 with other pending changes? | v2.3.0; the graph holds little data now |
| BC-D8 | Which seed slice first: models and benchmarks (technology narrative) or deals and financings (investment narrative)? | models and benchmarks, because the deal records need ModelVersion and Organization to link to |
