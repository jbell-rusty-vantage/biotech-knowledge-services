MATCH (s:Study {uid:'hu:study:nct03754842'})-[:HAS_OUTCOME]->(o:OutcomeDefinition {uid:'hu:outcome-definition:jensen-35998039-muscle'})
MATCH resultPath = (o)<-[:RESULT_FOR]-(r:StudyResult)-[st:STATED_IN]->(p:Publication {uid:'hu:publication:pmid-35998039'})
MATCH sourcePath = (a:Assertion)-[e:HAS_EVIDENCE]->(loc:SourceLocator)<-[:HAS_LOCATOR]-(snapshot:SourceSnapshot)<-[:HAS_SNAPSHOT]-(source:Source)
WHERE a.uid = st.assertionUid AND e.role = 'SUPPORTS'
RETURN resultPath, sourcePath, r.comparisonKind AS contrast, r.comparatorArmKey AS comparator, r.timepointText AS timepoint
ORDER BY contrast, loc.uid LIMIT 10;

