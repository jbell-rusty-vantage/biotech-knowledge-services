---
name: biotech-pubmed
description: Search PubMed and verify publication identities, trial links, corrections and cohort overlap while screening human intervention studies for a biotech assessment.
---

Use `pubmed_search` for discovery and `pubmed_get` for publication evidence. Both are available in the `pubmed` scope of the first-party trial-source MCP. With a local checkout the same operations are available through `python scripts/trial_sources.py pubmed-search` and `pubmed-get`.

- Build searches from ingredient pairs, formulations, product aliases, population and outcome synonyms. Keep at least one broad pass when a restrictive outcome or publication-type filter might miss a trial. Record the literal query, returned translation and warnings, page offsets, total count and cutoff. A PubMed search stops returning records at its 10,000-result boundary. Partition a larger query into disjoint date windows when completeness matters.
- Fetch the identified PMIDs in batches of up to 40 distinct IDs. Carry the source URL, retrieval time, raw-response digest, DOI, article types, abstract and correction/retraction references into screening. Record missing IDs explicitly. A registry identifier mentioned in an abstract is a proposed link. Check arms, population and study dates before merging cohorts.
- Match the reported intervention, population, comparator and measured outcome to the mission question. Preserve the distinction between a report of a trial, a correction, a reused placebo arm and an independent trial. Inspect dated full reports for endpoint contrasts, incomplete reporting and linked corrections before making an efficacy judgment.

[PubMed field and query reference](https://pubmed.ncbi.nlm.nih.gov/help/) · [First-party command and MCP setup](../../../docs/trial-source-tools.md)
