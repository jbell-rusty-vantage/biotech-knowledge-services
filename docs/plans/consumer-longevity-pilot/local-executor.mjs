// Run from the BKS repository root against the dedicated pilot volume only.
import { readFileSync, existsSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { randomBytes } from "node:crypto";
import * as kg from "../../../packages/kg-ops/dist/index.js";
import { createApp } from "../../../apps/executor/dist/app.js";
import { createContext } from "../../../apps/executor/dist/context.js";
import { loadModules } from "../../../apps/executor/dist/modules/loader.js";
const require = createRequire(new URL("../../../apps/executor/package.json", import.meta.url));
const { serve } = require("@hono/node-server");
const dir = ".scratch/consumer-longevity-pilot";
const graph = new kg.GraphClient({uri: "bolt://127.0.0.1:17687", username: "neo4j",
  password: readFileSync(dir + "/local-graph.password", "utf8").trim(), database: "neo4j"});
const pin = JSON.parse(readFileSync("schema/pinned/PIN.json", "utf8"));
const schema = kg.writeSchema();
if (pin.releaseId !== "biotech-schema-v2.3.0" || schema.schemaReleaseDigest !== pin.schemaReleaseDigest)
  throw Error("pilot release mismatch");
const inventory = async () => graph.read(async tx => (await tx.run(
  "MATCH (n) RETURN count(n) AS nodes")).records[0].get("nodes").toNumber());
const nodes = await inventory();
if (!nodes) {
  await kg.ensureOperationalState(graph, schema, {phase: "all"});
  await kg.installReleaseMarker(graph, pin, "consumer-longevity-20261124", pin.ddlDigest);
}
const markers = await graph.read(async tx => (await tx.run(
  "MATCH (m:KsReleaseMarker) RETURN m.releaseId AS releaseId, m.schemaReleaseDigest AS digest, m.ddlDigest AS ddl, m.migrationRunId AS installation")).records.map(r=>r.toObject()));
if (markers.length !== 1 || markers[0].installation !== "consumer-longevity-20261124" ||
    markers[0].releaseId !== pin.releaseId || markers[0].digest !== pin.schemaReleaseDigest || markers[0].ddl !== pin.ddlDigest)
  throw Error("unexpected release marker in pilot graph");
const key = kg.generateWitnessKeyPair("local-pilot");
const tokenPath = dir + "/executor.token";
if (!existsSync(tokenPath)) writeFileSync(tokenPath, randomBytes(32).toString("hex"), {flag:"wx"});
const token = readFileSync(tokenPath,"utf8").trim();
const env = { BKS_LOCAL_DEV:"1", BKS_LOCAL_DEV_ROLE:"reader", BKS_WITNESS_SIGNING_KEY:"local-only",
  BKS_EXECUTOR_TOKENS: JSON.stringify([{token,role:"writer",principalId:"pilot",installationId:"pilot",
    applicationId:"longevity",tenantId:"pilot",grants:["projection.write","read.internal"]}]) };
const writer = new kg.KnowledgeWriter(graph, {schema, witnessKeys: kg.parsePinnedKeys(key.kid+":"+key.publicKeyDer),
  signer:{kid:key.kid,key:key.privateKey}, authority:new kg.MemoryGrantAuthority(), issuer:"local-pilot",localDev:false});
const ctx = createContext(env,{graph:()=>graph,writer:()=>writer});
const app = createApp(ctx, await loadModules());
serve({fetch:app.fetch,hostname:"127.0.0.1",port:14020}, () => console.log(JSON.stringify({
  graph:"bks-longevity-20261124", marker:markers[0], fingerprint:ctx.workspace().manifest.workspaceFingerprint,
  executor:"http://127.0.0.1:14020"})));
