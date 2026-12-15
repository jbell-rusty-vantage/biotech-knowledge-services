# biotech-schema-v2.4.0

D3 clinical-trial reporting supports undetermined outcome priority, undetermined analysis classification and an across-arm time effect.

The evidence review concerns Jensen Figures 3A, 3B and 4D under study NCT03754842. Decision R-JD3-01 records the evidence, identity and comparator semantics. The three additive enum values use existing labels, relationships and physical indexes. The trial's inclusion decision and clinical evidence review have separate records.

Build and verify from the BKS root.

```powershell
node scripts/release/generate.mjs --release schema/source/biotech-schema-v2.4.0 --check
node scripts/release/verify.mjs --release schema/source/biotech-schema-v2.4.0
```

The parent is `biotech-schema-v2.3.0`. Source and generated files are identified by role in `release.json`. The generator inherited the parent EXPLAIN evidence since all catalog statements are identical.
