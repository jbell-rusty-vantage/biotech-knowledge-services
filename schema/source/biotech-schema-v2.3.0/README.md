# biotech-schema-v2.3.0

Minor release of `biotech-schema-v2.2.0` (decision R-BC1 in `decisions/DECISIONS.md`, owner approval 2026-11-23). Earlier releases stay immutable.

What changed (`release-source.yaml` releaseNotes): new module D14 computational biology (`ModelVersion`, `DataAssetVersion`, `BenchmarkVersion`, `EvaluationResult`, ten relationship types including the SUPPORT-gated `DESIGNED_WITH_MODEL` bridge), its predicates, qualifiers, requested identifier schemes, identity rules ID-17..ID-22, projection rules PR-12..PR-15 and forbidden implications, plus additive enum values in K, D2, D7 and D13. The design is `docs/plans/bio-computation-2026-11/PROPOSAL.md` in biotech-knowledge-services. EXPLAIN evidence (`query-catalog/explain.json`) is inherited unchanged because no query source changed.

Authored sources and generated files share this directory; `release.json` lists every file and its role. Reproduce and pin from biotech-knowledge-services:

```text
node scripts/release/generate.mjs --release schema/source/biotech-schema-v2.3.0 --check
node scripts/release/verify.mjs --release schema/source/biotech-schema-v2.3.0
pnpm schema:pin -- --release schema/source/biotech-schema-v2.3.0 --pinned-at <YYYY-MM-DD>
pnpm workspace:build && pnpm workspace:verify
```

Research only, not medical advice.
