import {readFileSync,writeFileSync} from "node:fs";
import * as kg from "../../../../packages/kg-ops/dist/index.js";
const read=p=>JSON.parse(readFileSync(p,"utf8"));
const nav="docs/plans/consumer-longevity-pilot/navigation",raw=".scratch/consumer-longevity-pilot";
const source=read("docs/plans/consumer-longevity-pilot/document-proof.json"),adjudication=read(nav+"/dxr04-adjudication.json");
const graph=new kg.GraphClient({uri:"bolt://127.0.0.1:17687",database:"neo4j",username:"neo4j",password:readFileSync(raw+"/local-graph.password","utf8").trim()});
try {
  const svc=new kg.ReadService({model:kg.ReadModel.fromRelease(),bindings:["public","internal"].map(scope=>({ref:scope,scope,readAuthority:"session-routing",visibility:"application",client:graph}))});
  const reader={principalId:"dxr04-reader",installationId:"pilot",applicationId:"longevity",tenantId:"pilot",role:"reader",grants:[]};
  const op={opId:"positive",op:"documentEvidence",entityUid:adjudication.subjectUid,assertionUid:adjudication.assertionUid,snapshotHash:"sha256:"+source.sourceSha256,limit:5};
  const uid=adjudication.records[0].adjudication;
  const request={schemaVersion:"biotech-knowledge-read-intent.v2",intentId:"dxr04-joined-read",purpose:"Recover attributed judgment and public page from a versioned document mention",
    pins:{schemaReleaseDigest:adjudication.release},bindingRef:"public",limits:{rowCap:10,timeoutMs:6000},consistency:{mode:"stable_revision"},
    operations:[op,{...op,opId:"wrongedition",snapshotHash:"sha256:"+"a".repeat(64)},{opId:"reverse",op:"evidence",uid,limit:5}]};
  const result=await svc.typed(request,reader);
  const internal=await svc.typed({...request,bindingRef:"internal",operations:[op]},{...reader,grants:["read.internal"]});
  const exact=internal.parts[0].rows[0]?.locator?.exact;
  const [positive,wrong,reverse]=result.parts;
  writeFileSync(raw+"/document-projection/document-read.json",JSON.stringify(result,null,2));
  const row=positive.rows[0],back=reverse.rows[0],expect=source.locatorWitness;
  if(positive.status!=="ok"||positive.rows.length!==1||row.adjudicationUid!==uid||row.chunkIndex!==14||
    row.verdict!=="DIRECTLY_SUPPORTED"||row.role!=="SUPPORTS"||row.origin!=="VERIFIER_FOUND"||
    row.locator.uid!==adjudication.locatorUid||row.locator.page!==16||exact!==expect.quote||wrong.status!=="empty"||
    back?.locator?.uid!==row.locator.uid||back?.snapshot?.contentHash!==op.snapshotHash)throw Error("Document read failed: "+JSON.stringify(result.parts.map(p=>({op:p.opId,status:p.status,count:p.rows.length,reasons:p.reasons}))));
  const report={surface:"BKS ReadService.typed, public binding, local in-process client",revision:result.consistency.graphRevision,
    digest:result.digests.resultDigest,forward:{entity:row.entityUid,chunk:row.chunkUid,index:row.chunkIndex,textVersion:row.textVersionHash,
    locator:row.locator.uid,page:row.locator.page,exact,exactSource:"Authorized internal typed read",start:row.locator.startOffset,end:row.locator.endOffset,
    assertion:row.assertionUid,adjudication:row.adjudicationUid,verdict:row.verdict,role:row.role,origin:row.origin},reverse:{page:back.locator.page,
    locator:back.locator.uid,source:back.source.canonicalUri,snapshot:back.snapshot.contentHash},wrongEdition:wrong.status};
  writeFileSync(nav+"/dxr04-readback.json",JSON.stringify(report,null,2)+"\n");
  console.log(JSON.stringify({rows:positive.rows.length,reverse:reverse.rows.length,negative:wrong.status,page:row.locator.page}));
} finally {await graph.close();}
