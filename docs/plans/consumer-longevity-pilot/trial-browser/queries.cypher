// Product to study to article to figure. Use Graph view and select a locator to see its URL.
MATCH path = (:ReviewProduct {id:'product:basis'})-[:HAS_STUDY_LEAD]->(:ReviewFamily)
             -[:HAS_SOURCE]->(:ReviewSource)-[:HAS_LOCATOR]->(:ReviewLocator)
RETURN path LIMIT 25;

// Jensen's five worked findings. Select a finding to see its measure and comparison.
MATCH path = (:ReviewFamily {id:'pmid:35998039'})-[:HAS_WORKED_FINDING]->
             (:ReviewFinding)-[:LOCATED_AT]->(:ReviewLocator)
RETURN path LIMIT 10;

// The original 30 families and their registrations or reports.
MATCH path = (:ReviewScreen {id:'screen:injury'})-[:SCREENED]->(:ReviewFamily)
             -[:HAS_SOURCE]->(:ReviewSource)
RETURN path LIMIT 25;

// Broader review. Available after loading the dated queue.
MATCH (:ReviewScreen {id:'screen:2026-12-02:oral-nr'})-[:QUEUES]->(f:ReviewFamily)
RETURN f.title AS trial, f.proposedRole AS evidenceRole, f.recommendation AS proposed,
       f.ownerStatus AS decision, f.sourceUrl AS source
ORDER BY f.rank;

// Show a retail product, its reader question and the original passages or cells.
MATCH path = (:ReviewProduct)-[:HAS_READER_QUESTION]->(:ReviewQuestion)-[:INSPECTS]->(:ReviewPassage)
RETURN path LIMIT 25;

// How does Jensen use the biopsy methods reference? Inspect each occurrence's path.
MATCH path = (:ReviewSource {id:'pmc:9675477'})-[:HAS_REFERENCE]->(entry:ReviewReference {entry:'B23'})
             -[:CITED_AT|CITES_WORK]->(:ReviewNode)
RETURN path LIMIT 15;

// Follow-up on eight search records. Expand the three RESOLVES_TO links to see existing cards.
MATCH path = (:ReviewScreen {id:'followup:oral-nr:2026-12-02'})-[:TRIAGED]->(:ReviewFollowup)
RETURN path LIMIT 10;
