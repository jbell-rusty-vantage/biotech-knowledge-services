# Grok High podcast research conductor

<a id="start"></a>
## Assignment

John selected the newest 400 transcript-bearing episodes of The Human Upgrade, the newest 400 transcript-bearing episodes of Boundless Life, and every available Huberman Lab transcript. The November 24 freeze contains 850 distinct published works, including 50 Huberman works. Eligibility precedes ranking. Publication time descending and asset ID break ties. The Biotech staging database holds both membership and the pinned raw transcript IDs under `podcast-high-400-400-all-huberman-2026-11-24`. This supersedes the pilot review stop and its 100/10/20 limits. The [original plan](RESEARCH-DERIVATIVES-PLAN.md#pilot) provides context for the derivatives and Studio.

Codex conducts the run in the BellLabs workspace. Each paid transcript pass uses the headless Cursor CLI with `grok-4.7-high`. John authorizes use of his entire monthly Cursor subscription. Keep separate billing for Cursor overages, external search and Jev visible. Preserve the account’s billing settings. If the included allowance is exhausted, finish independent classification, promotion and verification of completed work and report the provider’s actual limit. A pilot standard-rate estimate of $40 is unrelated to this run. The High worker records provider usage and model/tool traces on successful packets. Preserve any available provider accounting for failed attempts. A standard-rate equivalent alone cannot establish the subscription balance.

The approved expanded taxonomy is `7aa27e3a-56ef-4317-b41a-a39da7cda473`. John explicitly accepted the 27 labels across seven biotech facets from pilot draft `def62cd4-103d-4600-8eb7-0ff0280732ae` on November 24. Use this copy throughout this goal. The earlier 30 Low packets remain available. Only High outputs against the pinned transcript count here.

The setup processed the newest Asprey episode end to end on High (work `917335ca-baa1-4696-b7bc-bf9ec2699943`). Four claim candidates with verified quote anchors are staged. Jev classified four transcript windows with the accepted labels. The draft-package rollback check resolved all four claim references and saved their evidence directives within the test transaction. The episode has four web leads and actual Tavily and Crossref receipts. The dedicated capability probe observed a successful Cursor Task call. Tavily was exercised inside a real episode. Exa and Firecrawl have adapter tests and configured credential names. Their live provider calls have yet to be exercised. At handoff 849 High episodes remain. Use live status on every restart.

<a id="run"></a>
## Run from Biotech Knowledge Services

Open PowerShell in `C:\Users\Pinda\Proyectos\BellLabs\biotech\biotech-knowledge-services`. Read the workspace and repository AGENTS files and the workspace data-plane guide before using credentials. The commands read the established credentials by name. They never require pasting keys. Build if the compiled intake package is absent or stale.

```powershell
pnpm build
node --test packages/source-intake/research/analysis.test.mjs packages/source-intake/research/conductor.test.mjs
node packages/source-intake/research/conductor.mjs status
node packages/source-intake/research/conductor.mjs run 12
```

`run 12` keeps selecting up to twelve outstanding episodes at a time with three simultaneous Cursor sessions. It prints per-episode outcomes and a database reconciliation between batches. It resumes from saved High results. Use one conductor and allow it to finish. If a batch fails, inspect the show, eligible rank and validation error, fix the cause and resume. Use `batch 1 <stream> <first-rank>` to take the first outstanding item at or after that rank. This is a lower bound. Use `status` to verify that a requested episode was already completed. If the original terminal session disappears, check the process and database state before relaunching. Review rejected cached packets locally under the ignored runs directory. Keep receipts private. Preserve stable claim IDs, human decisions, notes and prior packages across retries.

```powershell
node packages/source-intake/research/describe.mjs describe 3 calibration high
node packages/source-intake/research/describe.mjs describe 3 all high
node packages/source-intake/research/promote.mjs
node packages/source-intake/research/conductor.mjs audit
```

The classifier and promoter can operate as new High results land. Run them again after the last transcript. Jev uses the accepted taxonomy on transcript windows, caches successful windows and records provider usage. The numeric argument is the cumulative dollar guard for the expanded Jev stage, initially $3 from the original classification estimate. Verify observed usage against remaining work. Use raw scores in Explore. Human labeling establishes threshold calibration later. Classification can finish before that review.

The promotion command creates editable claim research packages in groups of up to 25 adjacent show ranks once all episodes in a group have a staged derivation. It uses existing `si:claim` references and puts an evidence directive on each selection. It preserves human edits on rerun. `promote.mjs --verify` exercises the same store on one episode inside a rolled-back transaction. Model-selected claims are attributed research leads. John can edit and seal a draft for later deep research. Graph publication and launching a Mission Control research mission are separate operator actions.

The final `audit` exits nonzero while any show is below target, any accepted descriptor coverage is incomplete, a claim count differs, a claim lacks its promotion receipt, a window has a gap or overlap, or a returned model is unconfirmed. The `status` command is for monitoring. The operator also checks the sparse-case dispositions, review UI and actual provider limits.

<a id="quality"></a>
## Evidence to verify

- For each of the 850 members, confirm a High packet for the frozen transcript with raw-to-prepared alignment, grounded summaries, complete concept segments, entities, research directions and a search receipt. Preserve uncertain transcription and attribute health assertions. Spot-check one representative episode per show early and periodically as source quality changes.
- Give every Cursor Grok High worker the following standing search instruction: “You may use up to three focused web searches per episode across providers. Choose query terms from the guest’s name or expertise, the main company they represent or discuss when relevant, and the episode’s major topics. Combine those terms around the claim or research question you are investigating. Prefer primary sources and stop when you have enough evidence.” If there is no relevant guest or company, use the topic and claim. Prefer native search when available, with Tavily, Exa or Firecrawl as fallbacks. The setup probe verified read-only claim-verifier delegation and observed native search being rejected.
- Aim for two to four useful, distinct claims per transcript. Each has a short verbatim quote in a cited raw chunk, speaker if known, available media time, evidence needs, research priority and potential commercial interest. Record a specific gap for a genuinely sparse episode. Review sparse cases individually and repair avoidable extraction failures. Preserve the distinction between a shortlist, a staged candidate, a package selection and an adjudicated claim.
- Reconcile the three show targets against High packets, staged derivations and complete Jev windows. Check window continuity against each pinned transcript, expected window count and accepted taxonomy ID. Review any missing, overlapping or stale records. Compare every eligible claim reference against draft selections or its subsequent human disposition. Re-running promotion should produce zero additional packages. A complete set of nonempty groups would produce 34 drafts (16 Asprey, 16 Greenfield and 2 Huberman).
- Open the expanded corpus and taxonomy in the local Studio on port 3104, then inspect work details and Packages. Verify transcript and topic search, sample raw/edited passages, claim source quotes, saved directives and an editable draft. Correct any integration failure. Report counts by show, sparse and failed episodes, search-provider usage, claim and package totals, classifier coverage and actual billing evidence separately. The goal ends at reconciliation, or at a concrete external blocker after useful independent work is exhausted.

