# Eight company evidence dossiers

<a id="start"></a>

The strongest supplement conclusions concern specific exposures and endpoints. NR alone and the NR/pterostilbene combination raised whole-blood NAD+ in controlled trials. Urolithin A had mixed functional results, with several primary endpoints unmet. Qualia's branded pilot did not move the four primary inflammatory markers. For the four diagnostic companies, the sources describe measurement, prediction or association. None of the checked studies established improved clinical outcomes from following the recommendation on the selected report.

| Dossier | US-facing listings or purchase options observed on November 24, 2026 | Selected edition and evidence boundary |
|---|---:|---|
| [Qualia](qualia.md#start) | 18 | L202, nine active lines. Sponsor studied the branded mix. Lot identity unresolved. |
| [Timeline](timeline.md#start) | 19 | Mitopure vegan softgels, one active. Patent example includes gelatin. |
| [Niagen](niagen.md#start) | 16 | Tru Niagen V12.3, NR chloride. Blood NAD+ is a biochemical outcome. |
| [Elysium](elysium.md#start) | 12 | Basis, two actives. Combination trial and higher-dose recovery trial address different questions. |
| [TruDiagnostic](trudiagnostic.md#start) | 4 | TruAge public FAQ plus archived Xtra report, each with its own edition scope. |
| [Generation Lab](generation-lab.md#start) | 2 | One kit, two purchase plans. Publicly mapped example loci and unresolved candidates remain distinct. |
| [InsideTracker](insidetracker.md#start) | 50 | Ultimate US. Base, add-on, sex-qualified and measurement-method-unknown entries retained. |
| [GlycanAge](glycanage.md#start) | 4 | One test, four purchase plans. Sample report v3.1 separates peaks, calculated indices and interpretation. |

**How to read the census.** The 125 rows describe what the inspected English-language US-facing shops, product feeds and linked categories exposed. A kit sold on subscription and a partner-only listing are commercial observations. Neither creates a new diagnostic algorithm. The CSV retains distinct handles, purchase plans and available variant names. It includes accessories, gifts and bundles. Direct-feed availability and placement on a storefront are recorded separately. Checkout, non-US editions, private-provider contracts and mutually exclusive retail promotions were outside this capture. Aggregate unique-product and market-share counts cannot be obtained by summing these rows. [Catalog rows](offers.csv) · [Member and role ledger](members.csv) · [Snapshot hashes and dated URLs](sources.json)

<a id="facets"></a>

## Diagnostic measurement and inference

| Offering | Specimen and measured signal | Derived or inferred output | Interpretation and main unknown |
|---|---|---|---|
| TruAge | Blood DNA methylation, epigenetics | OMICmAge, DunedinPACE, SYMPHONYAge, biomarker proxies | Vendor advice linked to a report row. Commercial pipeline build and one-to-one mapping of all advertised markers unknown. |
| SystemAge | At-home blood, methylation on a customized chip | Overall and system-specific BioNoise scores and age estimates | Action plan and provider consultation. Individual-example membership can be traced, but output weights, calibration and person-level validation denominator remain open. |
| InsideTracker Ultimate | Venous blood chemistry and hematology | Ranges, category scores and optional biological age | Personalized plan and suggested retest. Assay instrument, equations and the effect of following the advice remain unresolved. |
| GlycanAge | Finger-prick blood, plasma IgG glycan profiling | Relative glycan features, biological age, age rank | Age-group comparison and lifestyle guidance. Current calibration and reference composition remain proprietary. |

All four are consumer-facing, with provider-facing services or partner laboratories where documented. This cohort directly covers epigenetics, glycomics, clinical chemistry and hematology. It includes protein-related metrics as individual chemistry targets or as inferred proxies. None of the four selected editions demonstrated a directly measured broad proteomic panel. Germline variation, microbiome sequencing, imaging, direct broad metabolomics and device-measured physiological or functional signals have no selected diagnostic edition here. Strength and walking distance appear as study endpoints, and wearable inputs can feed InsideTracker, without becoming members of its blood assay. [Per-source roles](members.csv)

## Case searches and synthesis

The same Europe PMC design filter was run with appropriate brand and compound aliases for every company. The captured first page retained up to 25 records per query. The total hits in table order were 0, 1, 26, 1, 2, 1, 0 and 0. The supplement full-text naming variants and the inclusion of compound aliases bring unrelated records and distinct disease contexts into the candidate set. A zero is an index search result. It cannot exclude a report published under another name. Query URLs in the source manifest reproduce the searches. See the Niagen and TruDiagnostic dossiers for the study designs, co-interventions, denominators and limits on transfer. [Captured search URLs and digests](sources.json)

No pooled estimate was calculated. The eligible material differs in age group, disease status, ingredient or combination, instrument, comparator, biomarker and follow-up. Customer accounts, one-person multi-intervention cases, uncontrolled biomarker series and blinded randomized trials require separate interpretations. The two NR-based controlled studies share a biochemical question, but they compare different exposures and doses. Pooling them would not answer whether either retail edition extends healthy life.

## Replay

From the Biotech Knowledge Services repository, run the public capture script, then the catalog supplement, then the inventory extraction. They require Python with requests, BeautifulSoup and PyMuPDF. Existing captures are reused. The original records' hashes allow a replay to distinguish unchanged inputs from a vendor update. [First capture](../capture_public.py) · [Catalog and case capture](capture_catalogs.py) · [Inventory extraction](build_inventories.py)

```powershell
python -B docs/plans/consumer-longevity-pilot/capture_public.py
python -B docs/plans/consumer-longevity-pilot/dossiers/capture_catalogs.py
python -B docs/plans/consumer-longevity-pilot/dossiers/build_inventories.py
```

Eve produced an initial findings file and attempted local planning for all eight companies. The eight original drafts were rejected at parsing. The dossier text and inventories include separately attributable Codex source checks. Readback and admission belong to the executor evidence for the corrected batches. [First-pass contracts, usage and limitations](../eve/README.md#start) · [Original output hashes](../eve/mission-results.json)
