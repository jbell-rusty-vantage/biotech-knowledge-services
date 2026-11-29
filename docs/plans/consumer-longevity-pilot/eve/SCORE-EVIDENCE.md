# Scientific answer and citation scorecard

<a id="start"></a>

On the ten fixed questions, original Eve findings answered **8/10** and the local graph returned **10/10**. The two gains were diagnostic. Eve gave the archived TruAge page range but did not associate the advice with the HbA1c row. It also placed ApoB on the InsideTracker platform's general list without deciding whether the selected Ultimate panel included it. A separate Eve review with the embedding tool recovered the HbA1c row and identified competing matches.

| Domain and arm | Scientific answer | Located report page and row, or source section | Competing evidence surfaced | Appropriate abstention | False merges | Unsupported efficacy or clinical utility |
|---|---:|---:|---:|---:|---:|---:|
| Supplements, original Eve findings | 6/6 | 6/6 | 2/2 | 1/1 | 0/6 | 0/6 |
| Supplements, fixed local reads | 6/6 | 6/6 | 0/2 | 1/1 | 0/6 | 0/6 |
| Diagnostics, original Eve findings | 2/4 | 2/4 | 0/1 | — | 0/4 | 0/4 |
| Diagnostics, fixed local reads | 4/4 | 4/4 | 0/1 | — | 0/4 | 0/4 |
| Diagnostics, follow-up Eve review, Q07 only | 1/1 | 1/1 | 1/1 | — | 0/1 | 0/1 |

**Answer and locator are separate judgments.** For Q09 Eve pointed to the Ultimate subsection where a reader could resolve ApoB, while its answer stopped at platform coverage. For Q10 it correctly classified age as inferred but missed the page 4 age panel. All ten local locator IDs resolved to the corresponding snapshot; the patent read returned Example 2's shell table and named the Example 3 investigational capsule. The cross-reference confirming that use appears in a separate patent passage. Section precision does not imply that one returned quote proves every element of a multi-source answer. Across the two paginated questions, original Eve recovered 0/2 exact page-and-row/panel locations and the fixed reads recovered 2/2.

**Where the graph response lost context.** Q02 asks about the Qualia primary result, Q04 tests the patent-versus-retail shell mismatch and Q07 has competing report rows. The disclosure score credits an answer only when it surfaces both sides of the tension. The original Qualia and Timeline reports did this. Each narrow graph read returned the requested result or absence, without returning the competing marketing claim, patent-side quote or wrong row in that reply. The apparent drop measures what each surface showed the reader. Graph content elsewhere earns no credit here. The sole abstention case was Q04, the unsupported transfer of a gelatin shell to the retail vegan edition. There were zero observed false merges or unsupported benefit claims **within these ten answers**.

**Interpretation.** This is a retrospective Codex grading of existing dossier fields and fixed parameterized graph answers against visible acceptance criteria. The original Eve runs were asked for dossiers rather than given these exact questions. The paired difference combines changed graph contents, Codex correction and a fixed read plan. The ten purposively selected questions supply no blinded estimate of end-user accuracy. The follow-up reviewer used a changed tool instruction and a new evidence capability in one case. [Per-case judgments, source pointers and hashes](score-evidence.jsonl) · [Frozen input manifest](score-inputs.json) · [Fixed read definitions](../readback.mjs)

**Replay.** From BKS, run the following command with the original mission store and the archived graph responses present. The grader checks hashes before reporting. A new graph execution will have different latency fields, so the private score-freeze copies preserve the exact scored bytes. To check live locator resolution separately, run the read-only resolver. [Grading script](score-evidence.py) · [Locator resolver](resolve-score-locators.mjs)

```powershell
python -B docs/plans/consumer-longevity-pilot/eve/score-evidence.py
```
