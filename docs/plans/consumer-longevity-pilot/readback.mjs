// Fixed acceptance queries. Invoked after local admission or against the separate restore.
import fs from "node:fs";
import {GraphClient,toJson} from "../../../packages/kg-ops/dist/index.js";
const dir=".scratch/consumer-longevity-pilot";
const restored=process.argv.includes("--restore");
const client=new GraphClient({uri:restored?"bolt://127.0.0.2:17688":"bolt://127.0.0.1:17687",username:"neo4j",database:"neo4j",password:fs.readFileSync(dir+"/local-graph.password","utf8").trim()});
const ref="MATCH (a)-[:HAS_EVIDENCE]->(l:SourceLocator)<-[:HAS_LOCATOR]-(s:SourceSnapshot)<-[:HAS_SNAPSHOT]-(src:Source) ";
const fields="l.uid AS locator, l.page AS page, src.canonicalUri AS url, s.contentHash AS sourceHash";
const specs=[
  ["Q01","Qualia","Which label states the amount of fisetin per serving?",`MATCH (a:Assertion)-[:HAS_SUBJECT]->(v:LabelVersion)-[d:DECLARES_COMPONENT]->(m:IngredientMaterial) WHERE v.name CONTAINS $edition AND m.name STARTS WITH $ingredient AND d.assertionUid=a.uid `+ref+"RETURN m.uid AS uid, d.amount AS amount,d.unitCode AS unit,"+fields+" LIMIT 1",{edition:"320866",ingredient:"Fisetin"},r=>r.amount===1400&&r.unit==="mg"&&r.url.endsWith("320866")],
  ["Q02","Qualia","What did the branded intervention show on its prespecified primary biomarkers?",`MATCH (use:Assertion {predicate:'RECOMMENDS_USE'})-[:HAS_SUBJECT]->(p:Product {name:$name})-[:HAS_VARIANT]->(v:ProductVariant)<-[:ADMINISTERS]-(comp)<-[:HAS_COMPONENT]-(arm)<-[:RESULT_FOR_ARM]-(r:StudyResult)-[:RESULT_FOR]->(o:OutcomeDefinition)
MATCH (a:Assertion {predicate:'STATED_IN'})-[:HAS_SUBJECT]->(r) `+ref+"RETURN r.uid AS uid,r.statisticalConclusion AS conclusion,o.priority AS priority,v.name AS studyEdition,"+fields+" LIMIT 1",{name:"Qualia Senolytic"},r=>r.conclusion==="NOT_SIGNIFICANT"&&r.priority==="PRIMARY"&&r.studyEdition.includes("4.4")],
  ["Q03","Timeline","Which study capsule incorporated urolithin A, and what supports the shell attribution?",`MATCH (c:InterventionComponent)-[d:ADMINISTERS]->(m:IngredientMaterial {name:$name}) MATCH (a:Assertion {uid:d.assertionUid}) `+ref+" WHERE l.exact CONTAINS 'Gelatin EP, NF' RETURN c.uid AS uid,c.name AS edition,c.dosageForm AS form,"+fields+" LIMIT 1",{name:"Urolithin A"},r=>r.edition.includes("Example 3")&&r.form==="soft gel capsule"&&r.url.includes("US11969408B2")],
  ["Q04","Timeline","Does the evidence tie the patent gelatin shell to the current vegan edition?",`MATCH (a:Assertion {predicate:'RECOMMENDS_USE'})-[:HAS_SUBJECT]->(p:Product {name:$name}) `+ref+" RETURN p.uid AS uid,l.exact AS direction, EXISTS { MATCH (p)-[:HAS_VARIANT]->(:ProductVariant)<-[:ADMINISTERS]-(:InterventionComponent {name:'US11969408B2 Example 3 investigational softgel'}) } AS linked,"+fields+" LIMIT 1",{name:"Mitopure vegan softgels"},r=>r.linked===false&&r.direction.includes("vegan")],
  ["Q05","Niagen","How much NR chloride is declared on the selected Tru Niagen label?",`MATCH (lv:LabelVersion)-[d:DECLARES_COMPONENT]->(m:IngredientMaterial {name:$name}) WHERE lv.name CONTAINS '323170' MATCH (a:Assertion {uid:d.assertionUid}) `+ref+"RETURN m.uid AS uid,d.amount AS amount,"+fields+" LIMIT 1",{name:"Nicotinamide riboside chloride"},r=>r.amount===300&&r.url.endsWith("323170")],
  ["Q06","Elysium","Which other active accompanies NR chloride in the Basis facts panel?",`MATCH (lv:LabelVersion)-[d:DECLARES_COMPONENT]->(m:IngredientMaterial {name:$name}) WHERE lv.name STARTS WITH 'Basis' MATCH (a:Assertion {uid:d.assertionUid}) `+ref+"RETURN m.uid AS uid,d.amount AS amount,"+fields+" LIMIT 1",{name:"Pterostilbene"},r=>r.amount===50&&r.url.includes("basis-supplement")],
  ["Q07","TruDiagnostic","On which page and in which row does the report list berberine?",`MATCH (a:Assertion {predicate:'RECOMMENDS_USE'})-[:HAS_SUBJECT]->(m:ChemicalSubstance {name:$name}) `+ref+"RETURN m.uid AS uid,a.valueString AS scope,l.startOffset AS offset,"+fields+" LIMIT 1",{name:"Berberine"},r=>r.page===16&&r.offset===16270&&r.scope?.includes("HbA1c")],
  ["Q08","Generation Lab","Is the commercial SystemAge organ age a measured concentration or an estimate?",`MATCH (alg:AlgorithmVersion)-[:OUTPUTS_METRIC]->(m:Metric {name:$name}) MATCH (a:Assertion)-[:HAS_OBJECT]->(m) `+ref+"RETURN m.uid AS uid,m.defaultResultKind AS role,alg.versionBasis AS version,"+fields+" LIMIT 1",{name:"SystemAge organ and system biological ages"},r=>r.role==="INFERRED"&&r.version==="UNKNOWN"],
  ["Q09","InsideTracker","Is ApoB listed in the selected Ultimate panel?",`MATCH (t:LabTest {name:$test})-[d:MEASURES_METRIC]->(m:Metric {name:'Apolipoprotein B'}) MATCH (a:Assertion {uid:d.assertionUid}) `+ref+"RETURN m.uid AS uid,l.exact AS statement,"+fields+" LIMIT 1",{test:"InsideTracker Ultimate Plan"},r=>r.statement.includes("Ultimate Plan")&&r.statement.includes("ApoB")],
  ["Q10","GlycanAge","What kind of result is the age in the female sample report?",`MATCH (a:Assertion)-[:HAS_OBJECT]->(m:Metric {name:$name}) `+ref+" RETURN m.uid AS uid,m.defaultResultKind AS role,"+fields+" LIMIT 1",{name:"GlycanAge biological age"},r=>r.page===4&&r.role==="INFERRED"],
];
const results=[];
try{
  for(const [id,company,question,statement,parameters,gold] of specs){
    const t=performance.now();
    const rows=await client.read(async tx=>(await tx.run(statement,parameters)).records.map(r=>toJson(r.toObject())));
    const pass=rows.length===1&&gold(rows[0]);
    results.push({id,company,question,route:"fixed parameterized Cypher, local READ transaction",parameters,statement,rows,correct:pass,
      locatorRecovered:!!rows[0]?.locator,ms:Math.round(performance.now()-t),model:null,tokens:0,estimatedProviderCostUSD:0});
  }
}finally{await client.close();}
fs.writeFileSync(dir+"/readback"+(restored?"-restored":"")+".json",JSON.stringify(results,null,2));
console.log(results.map(r=>[r.id,r.correct,r.rows[0]?.uid]));
if(results.some(r=>!r.correct))process.exitCode=1;
