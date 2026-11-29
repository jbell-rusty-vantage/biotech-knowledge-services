# Supplements and consumer diagnostics fixture

Status is proposed for John's review against the installed biotech-schema-v2.3.0 release.

## Need

The round-two scorecard distinguishes missing evidence from facts that were present but unreachable. For example, the organization may be the object of a seller or investor relationship. A query starting only from assertions with the organization as subject misses that information. Q25 found two SystemAge accuracy assertions, while the catalog omitted their values. Three candidate catalog queries address those read defects. All three compiled with EXPLAIN on a private Neo4j 5.26.34 Community container. Executing their statements on synthetic rows returned the expected amount/unit, incoming organization link, legal status and locator IDs. The released catalog still serves its prior definitions. [Catalog patch](catalog-patch.json) · [Repeatable check](check-catalog.mjs) · [Round-two scorecard](../../../../../platform/agent-knowledge-services/agents/eve-research/results/r2-retrieval-2-2026-11/retrieval/scorecard.md#3-contradictions)

## Proposed representations

| Candidate | Evidence or question | Smallest change to review | Acceptance question |
| --- | --- | --- | --- |
| Compare-at price | C-td-016 quotes a bundle at USD 849 versus USD 998 separately. | Add a source-attributed comparison price with currency and basis such as sum of individual prices, prior price or list price. Keep seller, offer and observation date with it. | Can Q01 return both prices and the meaning of 998? |
| Test and performing lab | C-ew-clia describes unnamed partners. C-td-009 records certification with no published number in the reached sources. | Add an asserted test/offer-to-lab relationship with performing, reference or collection role. Attach a verified CLIA identifier to the identified lab or facility through its identifier scheme. | Can Q14 distinguish a named certified facility from a brand's general statement? |
| Cumulative funding | CEly-tc-serieb reports an approximate total by December 2016. Q26 asks about conflicting totals. | Add a cumulative-funding assertion with as-of date, currency, basis and whether the total includes debt. Preserve separately reported rounds and provenance. | Can two reported totals coexist without being added to each other or to round amounts? |
| OutcomeChange | Q29 found the ENERGIZE registration/publication discrepancy only in free text. | Represent a reported change with a link to each outcome definition and registry/report version, role before/after, timing and reporting source. Require evidence linking the two measures before classifying a switch. | Can retrieval return both definitions, their measurement time points and the source of the comparison? |
| INVOLVES role | CFH-seriesB names a lead investor. C-td-007 names an investor without a priced round. | Register a controlled role qualifier for asserted participation, with distinct lead investor, participant and sponsor values. Preserve other claimants and time bounds. | Can retrieval distinguish leadership from participation using the passage that names the role? |
| Bounded amounts | C-sp-entre-val reports a valuation above USD 500M. C-td-007 describes over USD 3M invested. | Add a bound operator and precision to a numeric assertion, including lower/upper endpoints for intervals. Preserve the displayed text and unit. | Does an equality query exclude those lower bounds, and does a threshold query handle them correctly? |

## Identity and evidence rules

Use the existing assertion, source snapshot and locator path. Preserve dates at their stated precision. A publication date can date a statement. A claim about an earlier event needs its own validity basis. Distinguish company-reported cumulative funding from an analyst calculation, and certification of a facility from certification of an offer. Give the two sides of a contradiction distinct assertions and evidence. Retrieve both when answering a disagreement question.

## Other recorded gaps

The diagnostics ledger also requests operating metrics with periods and reporting basis, confirmation levels for conflicting financing reports, and diagnostic-performance metric kinds. The supplement ledger requests standardized effect-size types and capture-method registration. Check the deployed method registry before proposing a new adapter ID. Evaluate sensitivity, specificity, ICC and standardized effects against their study populations and uncertainty fields before selecting vocabulary additions. None of these decisions follows from the success of the catalog checks.

## Decisions for John

1. Select which of the six representations belong in the next release. The lab link and outcome change add relationships. Price, funding, roles and bounds may fit existing assertion machinery with vocabulary changes.
2. Review the catalog patch independently. It retains the released K/Q-K-15 columns and adds literal values. The two new templates return incoming organization roles and substance status episodes with assertion and locator identifiers.
3. Decide whether the remaining reported gaps need another evidence pass. Keep the fixed question set and its gold answers when measuring the impact of any released change.
