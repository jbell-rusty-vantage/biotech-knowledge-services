# Jensen results on the promoted local release

The canonical v2.4.0 graph contains five source-reported findings on four outcomes. The admission included 26 proposals, verified 56 effects in two pages, and returned zero verification failures. Immediate replay returned `duplicate` with 64 nodes and 190 relationships before and after. These are technical fixture records. John's trial-family decision remains pending. [Recorded verification](verification.json)

| Measurement | Comparator and evidence | Result represented |
|---|---|---|
| Whole-blood NAD+ | NRPT versus matched placebo. Figure 3A, NAD+ plot, injury day and day 8. | Significant increase with supplementation. |
| Bulk muscle NAD+ | NRPT versus matched placebo. Figure 3B and Results, with a separate pair of values at Pre and day 8. | No significant supplementation effect detected. |
| Bulk muscle NAD+ | Time across both groups. Figure 3B marks day 8 versus Pre. The source caption defines the asterisk. | Significant increase after injury. The temporal reference is stored in the timepoint text. There is no comparator-arm key. |
| Quadriceps maximal voluntary contraction (MVC) | NRPT versus placebo across recovery visits at 50° and 70°. Figure 4D and its Results text. | No significant supplementation effect detected. The registered secondary outcome's description explicitly names quadriceps MVC. Its exact registry pointer supplies outcome-identity context for this result. |
| Quadriceps rate of force development (RFD) | Same paper, treatment arms and visits as MVC. Figure 4D and its Results text. | No significant supplementation effect detected. RFD has a separate outcome definition with undetermined priority. |

The stored result kind `OTHER` represents a qualitative report of the contrast. The authors' source words, significance classification and time or comparator carry the interpretation. Estimates, intervals, exact P values and numeric point-estimate directions remain empty. Both blood and muscle Figure 3 comparisons refer to the first, NAD+-specific plot in each panel. The assay does not resolve NAD+ inside an isolated muscle stem cell. The paper's analysis classification is undetermined for all five contrasts, irrespective of the observed registry's secondary outcome designation. Scope extends to the trial dose and participants. [Figure 3](https://insight.jci.org/articles/view/158314/figure/3) · [Figure 4](https://insight.jci.org/articles/view/158314/figure/4) · [Registry](https://clinicaltrials.gov/study/NCT03754842)

## See the two muscle contrasts

Open the [canonical Neo4j Browser](http://127.0.0.1:7493/browser/) and run the [tested query](muscle.cypher). It returned six paths, three pieces of supporting evidence for each of two native results. Select a result node to inspect the comparison, comparator arm and timepoint. Expand its publication assertion or select the exact source locator to view the Results paragraph, caption or image rectangle. A separate read filtering for a between-arm placebo contrast returned four results and excluded the injury-time result. The optional six-type GraphQL reader continues to serve its registered source-passage operation.

## Verify or reproduce

Use the release-installed local graph, the original Jensen registry and article captures, and the existing Jensen study, publication, arms and registered MVC outcome. The frozen capture of the Figure 3 image is stored beside the intent in the ignored local custody directory. To restore missing image bytes, download the [specific NCBI image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/73a1/9675477/667b88cf4c1f/jciinsight-7-158314-g191.jpg) to `.scratch/canonical-jensen/results-v2/jensen-figure-3.jpg`. The builder checks its SHA-256 against `c5d50fe43e5cfd0bb838f709d7e58cb6501d627a5498b9265362732c642a4af5` and checks that the article identifies those bytes' source URL. Its recorded capture time belongs to that pinned acquisition. A different digest needs review and new coordinates.

```powershell
$pilot = 'docs/plans/consumer-longevity-pilot/canonical-jensen'
python -B "$pilot/results-v2/build.py"
node "$pilot/admit.mjs" --results
node "$pilot/results-v2/readback.mjs"
python -B "$pilot/results-v2/verify.py"
```

The writer uses local signed admission with the stable effect key `canonical-jensen-results-v2`. The [graph readback](readback.mjs) independently resolves the study, outcomes, arm set, publication and asserting record. The [source check](verify.py) reopens eight distinct selectors across the article XML, labeled figure image and observed registry JSON. Fourteen result-to-evidence links include ten article passages/captions, three image references and one registry context pointer. Image hashes and coordinates identify the exact image inspected by the reviewer. The verification script checks that identity and geometry without interpreting chart pixels. [Intent builder](build.py) · [Installation and admission runbook](../RUN.md)

