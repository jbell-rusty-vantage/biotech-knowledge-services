import assert from "node:assert/strict";
import { readFileSync, writeFileSync } from "node:fs";
import { connect, requireMarker, rows, scratch } from "../graph.mjs";

const graph = connect();
const uidPrefix = "hu:study-result:jensen-35998039-";
const expected = {
  "blood-between": ["blood","BETWEEN_ARM","SIGNIFICANT", "3A"],
  "muscle-between": ["muscle","BETWEEN_ARM","NOT_SIGNIFICANT", "3B"],
  "muscle-time": ["muscle","TIME_EFFECT_ACROSS_ARMS","SIGNIFICANT", "3B"],
  "mvc-between": ["mvc","BETWEEN_ARM","NOT_SIGNIFICANT", "4D"],
  "rfd-between": ["rfd","BETWEEN_ARM","NOT_SIGNIFICANT", "4D"],
};
const study = "hu:study:nct03754842";
const pub = "hu:publication:pmid-35998039";
try {
  const marker = await requireMarker(graph);
  assert.equal(marker.releaseId, "biotech-schema-v2.4.0");
  const domain = await rows(graph, 
    "MATCH (:Study {uid:$study})-[:HAS_OUTCOME]->(o:OutcomeDefinition)<-[:RESULT_FOR]-(r:StudyResult) " +
    "MATCH (r)-[:RESULT_FOR_ARM]->(arm:StudyArm)<-[:HAS_ARM]-(:Study {uid:$study}) " +
    "MATCH (r)-[st:STATED_IN]->(p:Publication {uid:$pub}) " +
    "MATCH (a:Assertion {uid:st.assertionUid})-[:ASSERTED_BY]->(p) " +
    "RETURN r.uid AS uid, r.name AS name, r.resultText AS text, r.analysisKind AS analysis, r.comparisonKind AS contrast, " +
    "r.resultKind AS kind, r.statisticalConclusion AS conclusion, r.comparatorArmKey AS comparator, r.timepointText AS time, " +
    "r.estimate AS estimate, r.pValue AS p, r.intervalLower AS lo, r.intervalUpper AS hi, r.direction AS direction, " +
    "o.uid AS outcome, o.priority AS priority, a.uid AS assertion, collect(DISTINCT arm.armKey) AS arms ORDER BY uid",
    {study,pub});
  assert.equal(domain.length, Object.keys(expected).length);
  const evidence = await rows(graph,
    "MATCH (:Study {uid:$study})-[:HAS_OUTCOME]->(:OutcomeDefinition)<-[:RESULT_FOR]-(r:StudyResult)-[st:STATED_IN]->(:Publication {uid:$pub}) " +
    "MATCH (:Assertion {uid:st.assertionUid})-[e:HAS_EVIDENCE]->(l:SourceLocator)<-[:HAS_LOCATOR]-(ss:SourceSnapshot)<-[:HAS_SNAPSHOT]-(s:Source) " +
    "RETURN r.uid AS result, e.role AS role, l.uid AS locator, l.selectorKind AS selectorKind, l.exact AS exact, " +
    "l.selectorJson AS selector, ss.contentHash AS hash, s.canonicalUri AS source ORDER BY result, locator", {study,pub});
  for (const e of evidence) e.selector = JSON.parse(e.selector);
  for (const x of domain) {
    assert.ok(x.uid.startsWith(uidPrefix));
    const [key,contrast,conclusion,panel] = expected[x.uid.slice(uidPrefix.length)];
    const prior = key === "mvc";
    assert.equal(x.outcome,prior ? "hu:outcome-definition:nct03754842-strength-20201105" : "hu:outcome-definition:jensen-35998039-"+key);
    assert.equal(x.priority,prior ? "SECONDARY" : "UNDETERMINED");
    assert.equal(x.analysis,"UNDETERMINED");
    assert.equal(x.kind,"OTHER");
    assert.equal(x.contrast,contrast);
    assert.equal(x.conclusion,conclusion);
    assert.equal(x.comparator,contrast === "BETWEEN_ARM" ? "placebo" : null);
    assert.deepEqual(x.arms.sort(),["nrpt","placebo"]);
    for (const field of ["estimate","lo","hi","p","direction"]) assert.equal(x[field],null);
    const table = evidence.filter(e => e.result === x.uid);
    const passage = table.filter(e => e.role === "SUPPORTS" && e.selector.panel === panel && e.exact === x.text);
    assert.equal(passage.length,1);
    assert.ok(table.every(e => ["SUPPORTS","CONTEXT"].includes(e.role)));
    assert.equal(table.filter(e => e.role === "SUPPORTS" && e.selectorKind === "BOUNDING_BOX").length, panel === "4D" ? 0 : 1);
    assert.equal(table.filter(e => e.role === "CONTEXT" && e.exact?.includes("maximal voluntary contraction of the m. quadriceps femoris")).length, prior ? 1 : 0);
  }
  // Run the exact query provided to the visual Browser, returning the paths plus their testable identities.
  const cypher = readFileSync(new URL("muscle.cypher",import.meta.url),"utf8").trim().replace(/;$/,"");
  const visual = await rows(graph,cypher);
  assert.equal(visual.length,6);
  assert.deepEqual([...new Set(visual.map(r=>r.contrast))].sort(),["BETWEEN_ARM","TIME_EFFECT_ACROSS_ARMS"]);
  const filtered = await rows(graph,"MATCH (:Study {uid:$study})-[:HAS_OUTCOME]->(:OutcomeDefinition)<-[:RESULT_FOR]-(r:StudyResult) " +
    "WHERE r.comparisonKind='BETWEEN_ARM' AND r.comparatorArmKey='placebo' RETURN r.uid AS uid ORDER BY uid",{study});
  assert.equal(filtered.length,4);
  assert.ok(filtered.every(r=>r.uid !== uidPrefix+"muscle-time"));
  const destination = new URL("results-v2/readback.json",scratch);
  const proof = {marker, domain, evidence, comparatorFilter:filtered.map(r=>r.uid),browserPathRows:visual.length};
  writeFileSync(destination,JSON.stringify(proof,null,2));
  console.log(JSON.stringify({results:domain.length,outcomes:new Set(domain.map(x=>x.outcome)).size,
    evidenceEdges:evidence.length,verifiedBrowserPathRows:visual.length,betweenArmRows:filtered.length},null,2));
} finally { await graph.close(); }

