import assert from "node:assert/strict";
import {readFileSync, writeFileSync} from "node:fs";
import {connect, requireMarker, rows, scratch} from "./graph.mjs";

const graph = connect();
try {
  const marker = await requireMarker(graph);
  const records = await rows(graph, `
    MATCH (p:Product {uid: $product})-[:HAS_VARIANT]->(v:ProductVariant)
          <-[:ADMINISTERS]-(component:InterventionComponent)<-[:HAS_COMPONENT]-(active:StudyArm)
          <-[:HAS_ARM]-(study:Study {uid: $study})-[:HAS_ARM]->(placebo:StudyArm {armKey: 'placebo'})
    MATCH (pub:Publication)-[reports:REPORTS_ON]->(study)
    MATCH (a:Assertion {uid: reports.assertionUid})-[support:HAS_EVIDENCE]->(locator:SourceLocator)
          <-[:HAS_LOCATOR]-(snapshot:SourceSnapshot)<-[:HAS_SNAPSHOT]-(source:Source)
    WHERE support.role='CONTEXT'
    RETURN p.name AS product, v.name AS edition, component.verbatimDoseText AS dose,
           active.armKey AS active, placebo.armKey AS comparator, study.uid AS studyUid,
           pub.uid AS publicationUid, locator.uid AS locatorUid, locator.selectorJson AS selector,
           locator.exact AS quote, snapshot.contentHash AS snapshotHash, source.canonicalUri AS sourceUrl
    ORDER BY locator.uid`, {product:"hu:product:elysium-basis", study:"hu:study:nct03754842"});
  const proof = records.map(({selector,...fields})=>({...fields,selector:JSON.parse(selector)}));
  const expected = readFileSync(new URL("intent.json",scratch),"utf8");
  const article = JSON.parse(expected).sources.find(s=>s.ref==="article");
  assert.equal(proof.length,3);
  assert.deepEqual(proof.map(x=>x.selector.panel).sort(),["3A","3B","4D"]);
  for (const row of proof) {
    const capture = article.locators.find(x=>x.selector.panel===row.selector.panel);
    assert.equal(row.snapshotHash,article.snapshot.contentHash);
    assert.equal(row.quote,capture.exact);
    assert.equal(row.selector.xpath,capture.selector.xpath);
    assert.equal(row.sourceUrl,article.source.canonicalUri);
    assert.equal(row.edition,"Basis as administered in NCT03754842");
    assert.equal(row.active,"nrpt");
    assert.equal(row.comparator,"placebo");
    assert.match(row.dose,/500 mg; PT, 100 mg.*twice daily/);
  }
  const held = await rows(graph,`MATCH (s:Study {uid:$study})-[:HAS_ARM]->(:StudyArm)<-[:RESULT_FOR_ARM]-(r:StudyResult)
                                  WHERE r.lastWriterRunId='canonical-jensen-fixture-v1'
                                  RETURN count(DISTINCT r) AS n`,{study:"hu:study:nct03754842"});
  assert.equal(Number(held[0].n),0);
  const registered = await rows(graph,`MATCH (s:Study {uid:$study})-[:HAS_OUTCOME]->(o:OutcomeDefinition)-[r:STATED_IN]->(v:RegistrationVersion)
    MATCH (a:Assertion {uid:r.assertionUid})-[:HAS_EVIDENCE]->(l:SourceLocator)
    RETURN o.priority AS priority, v.registrationId AS registrationId, l.exact AS measure`,{study:"hu:study:nct03754842"});
  assert.deepEqual(registered,[{priority:"SECONDARY",registrationId:"NCT03754842",measure:"Muscle strength"}]);
  writeFileSync(new URL("readback."+marker.releaseId+".json",scratch),JSON.stringify({evidence:proof,registered,historicalWriterStudyResultCount:0},null,2));
  console.log(JSON.stringify({panels:proof.map(r=>r.selector.panel),registered,historicalWriterStudyResultCount:0}));
} finally {await graph.close();}
