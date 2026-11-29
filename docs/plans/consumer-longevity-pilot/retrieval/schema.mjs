// An isolated generation and one candidate pool for all three arms. Never changes the default pointer.
import fs from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { openWorkspace } from "../../../../packages/schema-workspace/dist/workspace.js";
import { preparedIndexOf } from "../../../../packages/schema-workspace/dist/search.js";
import { loadEvalTasks } from "../../../../packages/schema-workspace/dist/eval.js";
import { exportCorpus } from "../../../../packages/schema-workspace/dist/semantic/corpus.js";
import { generate, defaultCustodyDir, readGeneration, readLedger, readPointer, recordUsage } from "../../../../packages/schema-workspace/dist/semantic/generation.js";
import { openAIProvider } from "../../../../packages/schema-workspace/dist/semantic/provider.js";
import { qualify } from "../../../../packages/schema-workspace/dist/semantic/qualify.js";
const dir = dirname(fileURLToPath(import.meta.url));
const pin = "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1";
const ws = openWorkspace(undefined, {expectRelease:pin});
// Include study and diagnostics nodes and edges, evidence adjudication, and the products, sources and organizations in scope.
// The selection reads only the schema. Gold labels and prompt strings never determine which cards enter the index.
const named = new Set(("Product ProductVariant ProductLabelVersion LabelVersion IngredientMaterial Compound Person Organization Source SourceLocator SourceSnapshot Chunk Assertion Adjudication Publication").split(" ").map(n=>"node:"+n));
for (const n of ["ingest-product-label","claim-to-evidence-report","ingest-study-publication","trace-answer-to-source","ingest-organization-profile","interest-conflict-disclosure"])
  named.add("task:"+n);
for (const n of ["RECOMMENDS_USE","RECOMMENDS_RETEST_INTERVAL"]) named.add("pred:"+n);
const index = ws.index.filter(r => named.has(r.id) || r.kind === "assessment" || (["D3","D4"].includes(r.module) && ["node","relationship"].includes(r.kind)));
const allowed = new Set(index.map(r=>r.id));
const scoped = {...ws,index,prepared:()=>preparedIndexOf(index),cardDigest:id=>allowed.has(id)?ws.cardDigest(id):undefined};
const corpus = exportCorpus(scoped).manifest;
const generationId = "longevity-pilot-" + corpus.corpusDigest.slice(7,19);
const custody = resolve(".scratch/consumer-longevity-pilot/schema-generations");
const previous = readPointer(defaultCustodyDir());
const oldUploads = JSON.parse(fs.readFileSync(join(defaultCustodyDir(),previous.generationId,"progress.json"),"utf8")).uploads;
const reusable = Object.fromEntries(corpus.documents.filter(d=>oldUploads[d.docId]?.sha256===d.sha256).map(d=>[d.docId,oldUploads[d.docId]]));
const stats = {generationId, corpus:corpus.counts, bytes:corpus.totals.bytes, tokensEst:corpus.totals.tokensEst, reusable:Object.keys(reusable).length, chargedSearchCeiling:50};
console.log(JSON.stringify(stats));
if (!process.argv.includes("--live")) process.exit();
if (corpus.counts.documents > 160 || corpus.totals.bytes > 480000) throw Error("Scoped corpus exceeded pilot cap");
fs.mkdirSync(join(custody,previous.generationId),{recursive:true});
fs.writeFileSync(join(custody,previous.generationId,"progress.json"),JSON.stringify({uploads:reusable}));
const provider = openAIProvider(process.env.OPENAI_API_KEY, {storeExpiryDays:1});
const ledger = readLedger(custody);
if (ledger.searchCalls + 30 > 50) throw Error("Search reservation exhausted");
const record = await generate({ws:scoped, provider, custodyDir:custody, generationId, reuseFrom:previous.generationId,maxUploads:48, maxGenerations:1,pollIntervalMs:1500});
if (record.status !== "ready") throw Error("Scoped generation was not ready: " + record.status);
const generation = readGeneration(generationId,custody);
const {tasks} = loadEvalTasks(join(dir,"../route-cases.jsonl"));
let providerSearchCalls = 0;
const metered = {...provider,search:(...args)=>{
  if (++providerSearchCalls + ledger.searchCalls > 50) throw Error("Search reservation exhausted");
  recordUsage(custody,{searchCalls:1});
  return provider.search(...args);
}};
const calls=[];
const report = await qualify({ws:scoped, generation, provider:metered, tasks, corpus, roundTripSample:5, onCall:c=>calls.push(c)});
const clean = obj => JSON.parse(JSON.stringify(obj).replace(/\b(?:vs|file)_[A-Za-z0-9_-]{8,}/g,"[provider-id]").replace(/\bfile-[a-zA-Z0-9]{10,}/g,"[provider-id]"));
const output = clean({scope:"Isolated pilot candidate pool; no full-release default qualification",stats,files:record.files,
  scopeDigest:corpus.corpusDigest,indexedCards:index.map(r=>({id:r.id,digest:r.cardDigest})),usageBytes:record.provider.usageBytes,storeExpiry:"1 day since last active",providerSearchCalls, calls,report});
fs.writeFileSync(join(dir,"schema-result.json"),JSON.stringify(output,null,2)+"\n");
console.log(JSON.stringify({providerSearchCalls, usageBytes:output.usageBytes,decision:report.decision,roundTrip:report.roundTrip, fallback:report.fallback.map(f=>f.passed)}));
