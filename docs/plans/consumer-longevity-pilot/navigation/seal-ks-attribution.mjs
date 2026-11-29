// Local BKS delivery adapter for the frozen KS report seal. Keys/envelopes stay in ignored custody.
import { createHash,createPublicKey,generateKeyPairSync,sign,verify } from "node:crypto";
import { mkdirSync,readFileSync,writeFileSync,existsSync } from "node:fs";
import { canonicalize,SealedVerificationBody } from "../../../../packages/contracts/dist/index.js";
const root=".scratch/consumer-longevity-pilot", dir=root+"/document-projection";
mkdirSync(dir,{recursive:true});
const read=p=>JSON.parse(readFileSync(p,"utf8"));
const sum=b=>createHash("sha256").update(b).digest("hex");
const guard=(condition,message)=>{if(!condition)throw Error(message)};
const ks=read("docs/plans/consumer-longevity-pilot/retrieval/ks-source-judgment.json");
const evidenceRoot=root+"/verification-component/"+ks.evidenceRoot+"/";
const pinned=(file,digest)=>{const bytes=readFileSync(evidenceRoot+file);guard(sum(bytes)===digest,"Changed KS input "+file);return JSON.parse(bytes)};
const frozen=pinned("frozen.json","e3ef08dcc53ae38569462274f46757979c1443a6474943b8feb00a274e0c205e");
const result=pinned("results.json","2a69a3a7f1b52564d3fac019ee55165f71d1496ea515e1ffc16d9a2383715558");
const seal=result.seal,judge=result.outcomes.judge;
const native=read(evidenceRoot+"verified-seal.json");
const digest=data=>"sha256:"+sum(data);
const trustedKeyHex="3b8020e73913a613d941b219b92a875a813613db52ae5d2924b972bf4526ce53";
const nativeKey=createPublicKey({key:Buffer.from("302a300506032b6570032100"+trustedKeyHex,"hex"),format:"der",type:"spki"});
guard(native.keyStatus==="active" && native.publicKeyHex===trustedKeyHex && native.signed.keyId==="qualia-seal-e0e8e285" &&
  native.signed.manifestDigest===seal.head && digest(canonicalize(native.manifest))===seal.head &&
  verify(null,Buffer.from(canonicalize(native.signed)),nativeKey,Buffer.from(native.signatureHex,"hex")),"Invalid native KS signed manifest");
const family=Buffer.from(native.observationsFamilyBase64,"base64");
guard(digest(family)===native.manifest.families.find(f=>f.family==="observations")?.ref.digest,"Invalid observation-family digest");
const refs=JSON.parse(family).value;
guard(refs.length===3 && native.observations.length===3 && native.observations.every(o=>refs.includes(o.digest)&&digest(canonicalize(o.record))===o.digest),
  "Incomplete or invalid observation family");
for(const [index,name,verdict] of [[0,"attribution","full_support"],[1,"negative-control","insufficient_evidence"]]){
  const o=native.observations.find(o=>o.digest===judge.operation.observations[index].digest);
  guard(o?.record.target.id==="truage-row-eval-support-"+name && o.record.outcome.verdict===verdict,"KS signed judgment binding mismatch");
}
guard(seal.head===seal.manifest.digest && seal.head===ks.seal.head && seal.report.digest===ks.report.digest &&
  seal.runId===judge.operation.runId && seal.runId===result.outcomes.auditor.operation.runId && seal.observations===3,"KS report/run or observation identity mismatch");
const positive=judge.judgments.find(j=>j.setIndex===0),negative=judge.judgments.find(j=>j.setIndex===1);
guard(positive?.verdict==="full_support" && negative?.verdict==="insufficient_evidence","Unexpected KS verdict or negative control");
const original=read(root+"/intents/truage.json"),plan=read(root+"/batches/truage/plan.json");
const locator=plan.sources[0].locators[0], declaration=original.sources[0].locators[0], evidence=frozen.assertions[0].evidence[0];
guard(frozen.assertions[0].proposition===ks.claims[0].statement && evidence.sourceUrl===ks.source &&
  ks.source===plan.sources[0].canonicalUri && declaration.page===ks.supportingSpan.page && declaration.endOffset===ks.supportingSpan.end &&
  declaration.startOffset>=ks.supportingSpan.start && declaration.selector.basis==="text-version/"+ks.textVersionHash &&
  evidence.quote.includes("HbA1c") && evidence.quote.endsWith(declaration.exact),"KS assertion or fragment does not match BKS evidence");
const projection=read("docs/plans/consumer-longevity-pilot/navigation/dxr04-projection.json");
guard(projection.locatorUid===locator.uid && plan.proposals.find(p=>p.proposalId==="vendor-row").mints.assertion===projection.assertionUid,"BKS effect mismatch");
const observation=judge.operation.observations[0];
const issuer="local-bks-ks-report-adapter",kid="dxr04-local-verifier";
const body=SealedVerificationBody.parse({format:"bks-sealed-verification.v1",ref:"dxr04:attribution:"+seal.runId,
  issuer,judgmentId:"support-"+seal.runId,assertionUid:projection.assertionUid,adjudicationKind:"SUPPORT",
  verdict:"DIRECTLY_SUPPORTED",mechanicalStatus:"passed",policyOutcome:"PASS",judgeKind:"LLM",
  methodVersion:"ks-report-observe/"+judge.model+"/bks-local-map-v1", rationale:positive.reason,
  evidence:[{locatorUid:locator.uid,selectorDigest:locator.selectorDigest,role:"SUPPORTS",origin:"VERIFIER_FOUND"}],
  run:{system:"ks-verification",runId:seal.runId,bundleDigest:seal.head},
  extra:{nativeReportDigest:seal.report.digest,observationDigest:observation.digest,clinicalControl:negative.verdict},
  sealedAt:"2026-11-24T00:00:00Z"});
// Keep the first seal timestamp and key on replay. Bind the semantic fields before trusting an existing local seal.
if(existsSync(dir+"/sealed.json")) {
  const prior=read(dir+"/sealed.json");
  guard(canonicalize({...prior.body,sealedAt:body.sealedAt})===canonicalize(body),"Existing custody contains a different judgment");
} else {
  body.sealedAt=new Date().toISOString();
  const {privateKey,publicKey}=generateKeyPairSync("ed25519");
  const signature=sign(null,Buffer.from(canonicalize(body)),privateKey).toString("base64url");
  writeFileSync(dir+"/verifier-public.json",JSON.stringify({[kid]:publicKey.export({type:"spki",format:"der"}).toString("base64")}),{flag:"wx"});
  writeFileSync(dir+"/sealed.json",JSON.stringify({body,kid,signature}),{flag:"wx"});
}
console.log(JSON.stringify({issuer,ksRun:seal.runId,verdict:body.verdict,clinicalControl:negative.verdict}));
