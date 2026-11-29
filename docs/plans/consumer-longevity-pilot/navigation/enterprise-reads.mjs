import {readFileSync,writeFileSync} from "node:fs";
import * as kg from "../../../../packages/kg-ops/dist/index.js";
const root=".scratch/consumer-longevity-pilot",cfg={uri:"bolt://127.0.0.3:17689",database:"neo4j"};
const json=p=>JSON.parse(readFileSync(p,"utf8"));
const manifest=json(root+"/final-export/manifest.json");
if(manifest.exportDigest!=="sha256:c78d4112e6b3e4e214c56f849c25d6dfd45ef783e5a4469e0c8fa1300c90490a")throw Error("Expected the final pilot export");
const model=kg.ReadModel.fromRelease(),user="bks_dxr04_reader",pw=readFileSync(root+"/enterprise/reader.password","utf8").trim();
const admin=new kg.GraphClient({...cfg,username:"neo4j",password:readFileSync(root+"/enterprise/container.env","utf8").trim().slice("NEO4J_AUTH=neo4j/".length)});
const client=new kg.GraphClient({...cfg,username:user,password:pw});
try {
  const mark=await admin.read(async tx=>(await tx.run("MATCH (m:KsReleaseMarker) RETURN m.migrationRunId AS id")).records.map(r=>r.get("id")));
  if(JSON.stringify(mark)!==JSON.stringify(["consumer-longevity-20261124"]))throw Error("Wrong restore target");
  const sys=admin.driver.session({database:"system"});
  try {
    const users=await sys.run("SHOW USERS YIELD user WHERE user=$reader RETURN user",{reader:user});
    if(!users.records.length){
      for(const q of kg.readerRoleStatements(model,"internal")) await sys.run(q);
      await sys.run("CREATE USER bks_dxr04_reader SET PASSWORD $password CHANGE NOT REQUIRED",{password:pw});
      await sys.run("GRANT ROLE "+kg.READER_ROLES.internal+" TO bks_dxr04_reader");
    }
  }
  finally {await sys.close();}
  const probe=client.session("WRITE"),tx=probe.beginTransaction();
  let denial;
  try {await tx.run("CREATE (:BksReadAuthorityProbe)");} catch(e) {denial=e.code;}
  finally {await tx.rollback().catch(()=>{});await probe.close();}
  if(denial!=="Neo.ClientError.Security.Forbidden")throw Error("Reader did not demonstrate database write denial: "+denial);
  const svc=new kg.ReadService({model,bindings:[{ref:"internal",scope:"internal",client,readAuthority:"database-role",visibility:"database-rbac"}]});
  const reader={principalId:"enterprise-pilot-reader",installationId:"pilot",applicationId:"longevity",tenantId:"pilot",role:"reader",grants:["read.internal"]};
  const proof=json("docs/plans/consumer-longevity-pilot/navigation/dxr04-readback.json");
  const common={pins:{schemaReleaseDigest:model.schemaReleaseDigest},purpose:"Find the source witness on the restored final graph",bindingRef:"internal",
    limits:{timeoutMs:5000,rowCap:10},consistency:{mode:"stable_revision"}};
  const id=proof.forward.assertion,params={assertionUid:id},target=proof.forward.locator;
  const template=json("workspace/patterns/catalog.json").templates.find(t=>t.id==="QP/P-04d");
  const base={schemaVersion:"biotech-cypher-read-intent.v1",...common,parameters:params};
  const requests={typed:{schemaVersion:"biotech-knowledge-read-intent.v2",...common,intentId:"navigation-typed",operations:[{opId:"source",op:"evidence",uid:id,limit:10}]},
    catalog:{...base,intentId:"navigation-catalog",template:{id:template.id,statementDigest:template.statementDigest}},
    authored:{...base,intentId:"navigation-authored",statement:"MATCH (a:Assertion {uid:$assertionUid})-[e:HAS_EVIDENCE]->(l:SourceLocator)<-[:HAS_LOCATOR]-(s:SourceSnapshot) RETURN l.uid AS locatorUid, l.page AS page, e.role AS role, s.contentHash AS contentHash ORDER BY locatorUid LIMIT 10",
    parameterSchema:{assertionUid:{type:"string",pattern:"^hu:"}},resultSchema:{columns:["locatorUid","page","role","contentHash"].map(name=>({name}))},ordering:"statement"}};
  const explain=await svc.explain(requests.authored,reader),runs=[];
  for(let pass=1;pass<=2;pass++){
    for(const [arm,req] of Object.entries(requests)){
      const t=performance.now();
      const r=arm==="typed"?await svc.typed(req,reader):await svc.cypher(req,reader);
      const latencyMs=Math.round(performance.now()-t),part=r.parts[0],row=part.rows[0]??{};
      const locator=row.locator?.uid??row.locatorUid, page=row.locator?.page??row.page??null;
      const snapshot=row.snapshot?.contentHash??row["snap.contentHash"]??row.contentHash,role=row.edge?.role??row["ev.role"]??row.role;
      const selector=row["loc.selectorJson"]?JSON.parse(row["loc.selectorJson"]):null;
      runs.push({pass,arm,status:r.status,reasons:part.reasons,rows:part.rows.length,latencyMs,revision:r.consistency.graphRevision,
        locator,page,snapshot,role,selectorOffsets:selector?.refinedBy??null,expectedLocator:locator===target,digest:r.digests.resultDigest});
      writeFileSync(root+"/enterprise/"+arm+"-"+pass+".json",JSON.stringify(r));
    }
  }
  const checks={allSameRevision:new Set(runs.map(x=>x.revision)).size===1,allWitnesses:runs.every(x=>x.status==="ok"&&x.expectedLocator&&x.snapshot===proof.reverse.snapshot&&x.role==="SUPPORTS"),
    directPage:runs.filter(x=>x.arm!=="catalog").every(x=>x.page===16),templateSpan:runs.filter(x=>x.arm==="catalog").every(x=>x.selectorOffsets?.start===16270&&x.selectorOffsets?.end===16331)};
  writeFileSync(new URL("enterprise-comparison.json",import.meta.url),JSON.stringify({exportDigest:manifest.exportDigest,edition:"5.26.31 Enterprise evaluation",
    username:user,denial,explain:{accepted:explain.accepted,reasons:explain.reasons,policy:explain.policy,flags:explain.planFlags},requests,runs,checks},null,2)+"\n");
  console.log(JSON.stringify({checks,results:runs.map(x=>[x.arm,x.status,x.reasons])}));
  if(!Object.values(checks).every(Boolean))process.exitCode=1;
} finally {await client.close();await admin.close();}
