import { readFileSync,writeFileSync } from "node:fs";
const root=".scratch/consumer-longevity-pilot";
const token=readFileSync(root+"/executor.token","utf8").trim();
const base="http://127.0.0.1:14020";
const post=async (path,body)=>{
  const start=performance.now();
  const r=await fetch(base+path,{method:"POST",headers:{"x-api-key":token,"content-type":"application/json"},body:JSON.stringify(body),signal:AbortSignal.timeout(15000)});
  const data=await r.json();
  return {http:r.status,elapsedMs:Math.round(performance.now()-start),status:data.status??data.error?.code,
    reasons:data.reasons??data.error,consistency:data.consistency,digests:data.digests,
    parts:data.parts?.map(p=>({opId:p.opId,status:p.status,columns:p.columns,reasons:p.reasons,rows:p.rows}))};
};
const pin=await(await fetch(base+"/describe")).json();
if(pin.releaseId!=="biotech-schema-v2.3.0")throw Error("Pilot release mismatch");
const common={pins:{schemaReleaseDigest:pin.schemaReleaseDigest,workspaceFingerprint:pin.workspaceFingerprint,queryCatalogDigest:pin.queryCatalogDigest},
  purpose:"Retrieve the page and source locator cited by the TruAge report attribution",bindingRef:"internal",
  limits:{rowCap:10,timeoutMs:4000},consistency:{mode:"stable_revision"}};
const assertionUid="hu:assertion:cbb4080f82759f2ee9e55c35",parameters={assertionUid};
const template=JSON.parse(readFileSync("workspace/patterns/catalog.json")).templates.find(t=>t.id==="QP/P-04d");
const cypher={schemaVersion:"biotech-cypher-read-intent.v1",...common,parameters};
const statement="MATCH (a:Assertion {uid:$assertionUid})-[e:HAS_EVIDENCE]->(l:SourceLocator)<-[:HAS_LOCATOR]-(s:SourceSnapshot) RETURN l.uid AS locatorUid, l.page AS page, e.role AS role, s.contentHash AS contentHash ORDER BY locatorUid LIMIT 10";
const artifact={...cypher,intentId:"navigation-authored",statement,parameterSchema:{assertionUid:{type:"string",pattern:"^hu:"}},
  resultSchema:{columns:["locatorUid","page","role","contentHash"].map(name=>({name}))},ordering:"statement"};
const runs=[];
for (let pass=1;pass<=2;pass++) {
  const typed=await post("/kg/read",{...common,schemaVersion:"biotech-knowledge-read-intent.v2",intentId:"navigation-typed",
    operations:[{opId:"source",op:"evidence",uid:assertionUid,limit:10}]});
  const catalog=await post("/kg/read/cypher",{...cypher,intentId:"navigation-catalog",template:{id:template.id,statementDigest:template.statementDigest}});
  const authored=await post("/kg/read/cypher",artifact);
  runs.push({pass,typed,catalog,authored});
}
const target="hu:locator:6288e7588f9cac5b10fb";
const result={subject:assertionUid,targetLocator:target,template:template.id,release:pin.releaseId,
  arbitraryReadEnabled:Boolean(pin.capabilities["read.cypher"]),runs};
writeFileSync(root+"/decisions/read-results.json",JSON.stringify(result,null,2));
const summary={...result,runs:runs.map(r=>({pass:r.pass,...Object.fromEntries(["typed","catalog","authored"].map(k=>{
  const x=r[k];return [k,{http:x.http,status:x.status,elapsedMs:x.elapsedMs,consistency:{mode:x.consistency?.mode,graphRevision:x.consistency?.graphRevision},
    reasons:[...(x.reasons??[]),...(x.parts?.flatMap(p=>p.reasons??[])??[])],rows:x.parts?.reduce((n,p)=>n+p.rows.length,0),
    expectedLocatorFound:JSON.stringify(x.parts??[]).includes(target),digests:x.digests}];
}))}))};
writeFileSync(new URL("graph-reads.json",import.meta.url),JSON.stringify(summary,null,2)+"\n");
console.log(JSON.stringify(summary.runs.map(r=>[r.pass,...["typed","catalog","authored"].map(k=>[r[k].status,r[k].expectedLocatorFound,r[k].reasons])])))
