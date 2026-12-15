// Open in the canonical Browser on port 7493. The release marker identifies its installed schema.
MATCH (release:KsReleaseMarker)
RETURN release.releaseId AS release, release.schemaReleaseDigest AS schemaDigest,
       release.ddlDigest AS ddlDigest, release.migrationRunId AS installation;

// Start at the study formulation. See which arm administered it and which publication reports on the trial.
MATCH path = (product:Product {uid:'hu:product:elysium-basis'})-[:HAS_VARIANT]->(:ProductVariant)<-[:ADMINISTERS]-(:InterventionComponent)
             <-[:HAS_COMPONENT]-(:StudyArm)<-[:HAS_ARM]-(:Study)<-[:REPORTS_ON]-(:Publication)
RETURN path LIMIT 10;

// Show the comparator alongside the active material. Select the component to inspect dose and schedule.
MATCH path = (:Publication)-[:REPORTS_ON]->(:Study {uid:'hu:study:nct03754842'})-[:HAS_ARM]->(:StudyArm)
             -[:HAS_COMPONENT]->(:InterventionComponent)
RETURN path LIMIT 15;

// Follow the publication's assertion to source passages. Open locators to inspect exact wording and offsets.
MATCH (paper:Publication {uid:'hu:publication:pmid-35998039'})-[reports:REPORTS_ON]->(:Study)
MATCH path = (assertion:Assertion)-[:HAS_EVIDENCE]->(:SourceLocator)<-[:HAS_LOCATOR]-(:SourceSnapshot)
WHERE assertion.uid = reports.assertionUid
RETURN paper, path LIMIT 15;

// The two native Figure 3B comparisons and the evidence stated for each.
MATCH (s:Study {uid:'hu:study:nct03754842'})-[:HAS_OUTCOME]->(o:OutcomeDefinition {uid:'hu:outcome-definition:jensen-35998039-muscle'})
MATCH resultPath = (o)<-[:RESULT_FOR]-(r:StudyResult)-[st:STATED_IN]->(p:Publication {uid:'hu:publication:pmid-35998039'})
MATCH sourcePath = (a:Assertion)-[e:HAS_EVIDENCE]->(loc:SourceLocator)<-[:HAS_LOCATOR]-(snapshot:SourceSnapshot)<-[:HAS_SNAPSHOT]-(source:Source)
WHERE a.uid = st.assertionUid AND e.role = 'SUPPORTS'
RETURN resultPath, sourcePath, r.comparisonKind AS contrast, r.comparatorArmKey AS comparator, r.timepointText AS timepoint
ORDER BY contrast, loc.uid LIMIT 10;
