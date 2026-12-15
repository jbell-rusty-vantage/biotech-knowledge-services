import assert from "node:assert/strict";
import {createHash, randomBytes} from "node:crypto";
import {readFileSync, writeFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {createApp} from "../../../../apps/executor/dist/app.js";
import {createContext} from "../../../../apps/executor/dist/context.js";
import {loadModules} from "../../../../apps/executor/dist/modules/loader.js";
import * as kg from "../../../../packages/kg-ops/dist/index.js";
import {connect, requireMarker, rows, schema, scratch} from "./graph.mjs";

const args = process.argv.slice(2);
assert.ok(args.length === 0 || (args.length === 1 && args[0] === "--results"));
const results = args.includes("--results");
const file = name => new URL(name, results ? new URL("results-v2/", scratch) : scratch);
const save = (name, value) => writeFileSync(file(name), JSON.stringify(value, null, 2));
const graph = connect();
const token = randomBytes(32).toString("hex");
const effectKey = results ? "canonical-jensen-results-v2" : "canonical-jensen-fixture-v1";
const key = kg.generateWitnessKeyPair("canonical-jensen-local");
const writer = new kg.KnowledgeWriter(graph, {schema, plans: new kg.FilePlanStore(fileURLToPath(file("plans/"))),
  witnessKeys: kg.parsePinnedKeys(key.kid + ":" + key.publicKeyDer), signer: {kid:key.kid,key:key.privateKey},
  authority: new kg.MemoryGrantAuthority(), issuer:"canonical-jensen-local", localDev:false});
const env = {BKS_LOCAL_DEV:"1", BKS_WITNESS_SIGNING_KEY:"local-in-process-witness",
  BKS_EXECUTOR_TOKENS:JSON.stringify([{token, role:"writer", principalId:"research", installationId:"local-jensen",
    applicationId:"biotech", tenantId:"design-fixture", grants:["read.internal"]}])};
const ctx = createContext(env, {graph:()=>graph,writer:()=>writer});
const app = createApp(ctx, await loadModules());
async function call(path, body) {
  const response = await app.request(path, {method: body ? "POST":"GET",headers:{"x-api-key":token,"content-type":"application/json"},
    ...(body ? {body:JSON.stringify(body)} : {})});
  const value = await response.json();
  const missingReceipt = path.startsWith("/kg/receipt?") && response.status === 404 && value.found === false;
  if (!response.ok && !value.plan && !missingReceipt) throw Error(path + " " + JSON.stringify(value).slice(0,2400));
  return value;
}
async function inventory() {
  const [nodes] = await rows(graph, "MATCH (n) RETURN count(n) AS n");
  const [edges] = await rows(graph, "MATCH ()-[r]->() RETURN count(r) AS n");
  return {nodes:Number(nodes.n), relationships:Number(edges.n)};
}
try {
  const marker = await requireMarker(graph);
  const bytes = readFileSync(file("intent.json"));
  const inputHash = createHash("sha256").update(bytes).digest("hex");
  const recovered = await call("/kg/receipt?effectKey=" + effectKey);
  let applied;
  let request;
  if (recovered.found) {
    assert.equal(recovered.status, "applied");
    const custody = JSON.parse(readFileSync(file("submitted.json")));
    assert.equal(inputHash, custody.inputHash, "Changed first-capture fixture requires a separately reviewed correction");
    request = custody.request;
    applied = recovered;
  } else {
    const {plan} = await call("/kg/plan", JSON.parse(bytes));
    save("plan.json",plan);
    assert.equal(plan.outcome,"applicable",JSON.stringify({
      proposals:plan.proposals.filter(x=>!["admitted","noop_duplicate"].includes(x.disposition)).map(x=>[x.proposalId,x.reasons]),
      subjects:plan.subjects.filter(x=>x.reasons?.length).map(x=>[x.ref,x.reasons]),errors:plan.errors}));
    assert.ok(plan.proposals.some(x=>x.disposition === "admitted"));
    assert.ok(plan.proposals.every(x=>x.disposition === "admitted" || (results && x.disposition === "noop_duplicate")));
    const admission = {effectKey,planRef:plan.planRef,partialPolicy:"all"};
    request = {...admission, schemaVersion:"biotech-knowledge-apply.v2", expectedPlanDigest:plan.planDigest,
      intentDigest:plan.binding.intentDigest,witness:await call("/kg/admit",admission)};
    save("submitted.json",{request,inputHash});
    applied = await call("/kg/apply",request);
    save("receipt.json",applied);
    assert.equal(applied.outcome,"applied",JSON.stringify(applied.failure));
  }
  const before = await inventory();
  // A new invocation recovers the original applied receipt. An expired witness
  // from a previous process is never reissued just to repeat a completed write.
  let replayOutcome = "recovered_applied_receipt";
  if (!recovered.found) {
    const replay = await call("/kg/apply",request);
    assert.equal(replay.outcome,"duplicate");
    replayOutcome = replay.outcome;
  }
  const after = await inventory();
  assert.deepEqual(after,before);
  let checked = 0, cursor = 0;
  const pages = [];
  do {
    const page = await call("/kg/verify-effects",{effectKey,cursor,pageSize:50});
    assert.equal(page.failures,0);
    pages.push(page);
    checked += page.checked;
    cursor = page.nextCursor;
  } while (cursor !== null);
  const capturedRelease = JSON.parse(bytes).pins.schemaReleaseDigest;
  const suffix = recovered.found && capturedRelease !== marker.schemaReleaseDigest ? "." + marker.releaseId : "";
  save("effect-pages"+suffix+".json",pages);
  const summary = {marker,effectKey,planDigest:request.expectedPlanDigest,inputHash,
    admission:"local signed witness via in-process executor", replay:replayOutcome, before, after, checked, pages:pages.length};
  save(recovered.found ? "recovery"+suffix+".json":"summary.json",summary);
  console.log(JSON.stringify(summary,null,2));
} finally { await graph.close(); }
