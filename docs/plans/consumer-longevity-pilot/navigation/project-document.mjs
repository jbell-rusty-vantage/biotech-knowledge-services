// Applies only to the dedicated loopback pilot graph. All mutations go through KnowledgeWriter.
import { createHash } from "node:crypto";
import { existsSync,mkdirSync,readFileSync,writeFileSync } from "node:fs";
import { join } from "node:path";
import * as kg from "../../../../packages/kg-ops/dist/index.js";
const run=".scratch/consumer-longevity-pilot", folder=join(run,"document-projection");
mkdirSync(folder,{recursive:true});
const read=path=>JSON.parse(readFileSync(path,"utf8"));
const hash=data=>createHash("sha256").update(data).digest("hex");
const save=(name,data)=>writeFileSync(join(folder,name+".json"),JSON.stringify(data,null,2)+"\n");
const input=read(join(run,"intents/truage.json")),original=read(join(run,"batches/truage/plan.json"));
const graph=new kg.GraphClient({uri:"bolt://127.0.0.1:17687",database:"neo4j",username:"neo4j",password:readFileSync(run+"/local-graph.password","utf8").trim()});
const step=process.argv[2]??"projection";
if(!["projection","adjudication"].includes(step)) throw Error("Expected projection or adjudication");
const principal={principalId:"pilot-document-"+step,installationId:"pilot",applicationId:"longevity",tenantId:"pilot",
  grants:step==="projection"?["projection.write","projection.chunk.local"]:["adjudication.deliver"]};
const key=kg.generateWitnessKeyPair("local-document");
const custody=step==="adjudication"?new kg.FileVerificationCustody(join(folder,"custody"),new Map(Object.entries(read(join(folder,"verifier-public.json"))))):undefined;
const writer=new kg.KnowledgeWriter(graph,{authority:new kg.MemoryGrantAuthority(),localDev:false,issuer:"pilot-document",
  plans:new kg.FilePlanStore(join(folder,"plans")),witnessKeys:kg.parsePinnedKeys(key.kid+":"+key.publicKeyDer),signer:{kid:key.kid,key:key.privateKey},verifications:custody});
const source=original.sources[0], locator=source.locators[0], material=original.subjects.find(s=>s.ref==="material"),
  assertUid=original.proposals.find(p=>p.proposalId==="vendor-row").mints.assertion;
const body={schemaVersion:input.schemaVersion,intentId:"pilot-dxr04-"+step,pins:input.pins,
  context:{actor:{kind:"agent",id:principal.principalId},activityKind:step==="projection"?"PROJECTION":"VERIFICATION",
    run:{system:step==="projection"?"projection":"bks-local",runId:"local-dxr04-"+step}},
  basis:{creationOnly:{reason:"Version-bound DXR04 public report "+step}},subjects:[],proposals:[]};

async function build() {
  if(step==="adjudication") {
    const envelope=read(join(folder,"sealed.json"));
    const ref=await custody.put(envelope);
    await custody.get(ref.ref,ref.digest);
    body.proposals=[{proposalId:"attribution",kind:"adjudication",verificationRef:ref}];
    return;
  }
  const proof=read("docs/plans/consumer-longevity-pilot/document-proof.json");
  const chunks=readFileSync(join(run,"DXR04",proof.textVersionHash+"-chunks.jsonl"),"utf8").trim().split("\n").map(JSON.parse);
  const normalized=chunks.map(c=>c.text).join("");
  if(hash(normalized)!==proof.textVersionHash || hash(readFileSync(join(run,"DXR04/source.pdf")))!==proof.sourceSha256 || chunks.length!==proof.chunkCount) throw Error("Captured bytes or text version mismatch");
  const witness=proof.locatorWitness,locDecl=input.sources[0].locators[0];
  if(locDecl.page!==witness.pageOneBased || locDecl.startOffset!==witness.startOffset || locDecl.endOffset!==witness.endOffset ||
    locDecl.exact!==witness.quote || locDecl.selector.basis!=="text-version/"+proof.textVersionHash) throw Error("Source locator edition or row mismatch");
  const slice=Array.from(normalized).slice(witness.startOffset,witness.endOffset).join("");
  if(slice!==witness.quote) throw Error("Locator text mismatch");
  body.subjects=[["snapshot",source.snapshotUid,"SourceSnapshot"],["material",material.uid,"ChemicalSubstance"],["locator",locator.uid,"SourceLocator"]]
    .map(([ref,uid,nodeType])=>({ref,uid,nodeType,mode:"resolved"}));
  let offset=0,witnesses=0;
  for(const [idx,c] of chunks.entries()) {
    if(c.chunkIndex!==idx || c.startOffset!==offset || c.endOffset-c.startOffset!==Array.from(c.text).length || c.textVersionHash!==proof.textVersionHash || c.snapshotHash!==proof.sourceSha256)throw Error("Chunk sequence mismatch");
    offset=c.endOffset;
    const proposalId="chunk-"+idx;
    body.proposals.push({proposalId,kind:"projection.write",projection:{target:"document-chunk",snapshotRef:"snapshot",
      snapshotHash:"sha256:"+c.snapshotHash,textVersionHash:"sha256:"+c.textVersionHash,chunkIndex:idx,textBasis:"PDF_TEXT_LAYER",
      extractorVersion:"Firecrawl parse, client 1.23.1; backend build undisclosed",normalizationVersion:"NFC-LF-UTF8-codepoints/v1",
      chunkerVersion:c.chunkerVersion,startOffset:c.startOffset,endOffset:c.endOffset,text:c.text}});
    if(c.startOffset<=witness.startOffset && c.endOffset>=witness.endOffset) {
      if(!/\bberberine\b/i.test(c.text)||!c.text.includes("HbA1c"))throw Error("Witness chunk lacks named row and mention");
      witnesses++;
      for(const [id,relationshipType,toRef,derivationRule] of [["covers","COVERS_LOCATOR","locator","same-text-version-offset-containment/v1"],["mentions","MENTIONS","material","source-row-reviewed-entity-mention/v1"]])
        body.proposals.push({proposalId:id,dependsOn:[proposalId],kind:"projection.write",projection:{target:"derived-edge",relationshipType,
          fromRef:proposalId,toRef,derivationRule,derivedFromAssertions:[{uid:assertUid}]}});
    }
  }
  if(witnesses!==1)throw Error("Expected exactly one witness chunk");
}
try {
  const markers=await graph.read(async tx=>(await tx.run("MATCH (m:KsReleaseMarker) RETURN m.migrationRunId AS pilot,m.schemaReleaseDigest AS digest")).records.map(r=>r.toObject()),4000);
  if(markers.length!==1 || markers[0].pilot!=="consumer-longevity-20261124" || markers[0].digest!==input.pins.schemaReleaseDigest)throw Error("Unexpected graph marker");
  await build();
  const effectKey="consumer-dxr04-"+step+"-v1";
  const existing=await writer.receipt(principal,effectKey);
  let replay;
  if(!existing.found){
    const plan=await writer.plan(body,principal);
    save(step+"-plan",plan);
    if(plan.outcome!=="applicable")throw Error(JSON.stringify({outcome:plan.outcome,errors:plan.errors,subjects:plan.subjects.filter(s=>s.reasons.length).map(s=>s.reasons),reasons:plan.proposals.filter(p=>p.reasons.length).map(p=>[p.proposalId,p.reasons]).slice(0,4)}));
    const ref={effectKey,partialPolicy:"all",planRef:plan.planRef};
    const witness=await writer.admit(plan.planRef,ref,principal);
    const req={...ref,schemaVersion:"biotech-knowledge-apply.v2",expectedPlanDigest:plan.planDigest,intentDigest:plan.binding.intentDigest,witness};
    const receipt=await writer.apply(req,principal);
    if(receipt.outcome!=="applied")throw Error(JSON.stringify(receipt.failure??receipt.outcome));
    save(step+"-receipt",receipt);
    replay=(await writer.apply(req,principal)).outcome;
    if(replay!=="duplicate")throw Error("Unexpected duplicate replay");
  } else {
    const plan=await writer.plan(body,principal);
    if(plan.binding.intentDigest!==existing.receipt.intent.intentDigest)throw Error("Existing effect refers to a different intent");
    replay="existing applied receipt";
  }
  let cursor=0,checked=0;
  do { const v=await writer.verifyEffects(principal,effectKey,cursor,100); save(step+"-verify-"+cursor,v); if(v.failures)throw Error(JSON.stringify(v.items.filter(i=>!i.ok)));checked+=v.checked;cursor=v.nextCursor;} while(cursor!==null);
  const plan=read(join(folder,step+"-plan.json"));
  const summary={step,release:input.pins.schemaReleaseDigest,verifiedEffects:checked,replay,
    sourceSnapshot:source.snapshotUid,assertionUid:assertUid,locatorUid:locator.uid,subjectUid:material.uid,
    records:plan.proposals.map(p=>({id:p.proposalId,...p.mints}))};
  writeFileSync(new URL("dxr04-"+step+".json",import.meta.url),JSON.stringify(summary,null,2)+"\n");
  console.log(JSON.stringify({step,checked,replay}));
} finally {await graph.close();}
