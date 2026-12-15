import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { execute } from "graphql";
import neo4j from "neo4j-driver";
import { checkReadiness, loadCompatibilityMatrix } from "../dist/readiness.js";
import { sha256Digest } from "../dist/hash.js";
import { readerBuild, documentText, operationId } from "./projection.mjs";

const db = "neo4j";
const local = new URL("../../../.scratch/canonical-jensen/neo4j-auth.txt", import.meta.url);
const credentials = readFileSync(local, "utf8").trim();
assert.match(credentials, /^neo4j\/[a-f0-9]{48}$/i);
const driver = neo4j.driver("bolt://127.0.0.1:7693", neo4j.auth.basic("neo4j", credentials.slice(6)), {
  maxConnectionPoolSize: 3, connectionAcquisitionTimeout: 6000, maxTransactionRetryTime: 2000,
  telemetryDisabled: true
});

const {readinessSource:source, ddlDigest, schema, document, identity} = await readerBuild(driver);
const matrix = loadCompatibilityMatrix();
matrix.accept = [{releaseId: source.releaseId, schemaReleaseDigest: source.schemaReleaseDigest, reason:"exact fixture pin"}];
matrix.acceptReleaseDeclaredReadCompatibility = false;
const emptyRequirements = {format: "bks-consumer-index-requirements.v1", requirements: []};
let lastCheck;
let pendingCheck;
async function inspectTarget() {
  const report = await checkReadiness({driver, database:db, source, matrix, requiredIndexes:emptyRequirements,
    skipReleaseCheck:false, timeoutMs:10000});
  const installed = report.checks.release.installed;
  const targetMatches = installed?.migrationRunId === "canonical-jensen-local" && installed?.ddlDigest === ddlDigest;
  return { ...report, ready: report.ready && targetMatches, targetMatches };
}
function readiness() {
  if (lastCheck && Date.now() - lastCheck.at < 2500) return Promise.resolve(lastCheck.report);
  pendingCheck ??= inspectTarget().then(report => { lastCheck = {at:Date.now(),report}; return report; })
    .finally(() => { pendingCheck = undefined; });
  return pendingCheck;
}
const operation = { document:documentText, operationId };
const started = Math.round(process.uptime() * 1000);
const memoryMiB = bytes => Math.round(bytes / 1048576 * 10) / 10;

function write(res, status, payload) {
  res.writeHead(status, {"content-type":"application/json; charset=utf-8","cache-control":"no-store","x-content-type-options":"nosniff"});
  res.end(JSON.stringify(payload));
}
async function authorizedDocument(req) {
  if (!/^application\/json(?:\s*;|$)/i.test(req.headers["content-type"] ?? "")) return false;
  const chunks = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > 4096) return false;
    chunks.push(chunk);
  }
  try {
    const input = JSON.parse(Buffer.concat(chunks).toString("utf8"));
    if (!input || typeof input !== "object" || Array.isArray(input)) return false;
    if (!Object.keys(input).every(k => ["id","query","operationName","variables"].includes(k))) return false;
    if (input.operationName !== undefined && input.operationName !== "JensenEvidence") return false;
    if (input.variables !== undefined && (!input.variables || typeof input.variables !== "object"
        || Array.isArray(input.variables) || Object.keys(input.variables).length)) return false;
    if ("id" in input && input.id !== operationId) return false;
    if ("query" in input && (typeof input.query !== "string" || sha256Digest(input.query) !== operationId)) return false;
    return "id" in input || "query" in input;
  } catch { return false; }
}

const server = createServer(async (req, res) => {
  try {
    if (req.method === "GET" && req.url === "/identity") {
      write(res, 200, {...identity, startupToHandlerMs:started, rssMiB:memoryMiB(process.memoryUsage.rss()),
        processPeakRssMiB:memoryMiB(process.resourceUsage().maxRSS * 1024)}); return;
    }
    if (req.method === "GET" && req.url === "/operation") { write(res, 200, operation); return; }
    if (req.method === "GET" && req.url === "/readyz") {
      const report = await readiness(); write(res, report.ready ? 200 : 503, report); return;
    }
    if (req.method === "POST" && req.url === "/graphql") {
      if (!await authorizedDocument(req)) { write(res, 400, {error:"Use the registered JensenEvidence document or its ID."}); return; }
    } else if (!(req.method === "GET" && req.url === "/evidence")) { write(res, 404, {error:"Unknown route"}); return; }
    if (!(await readiness()).ready) { write(res, 503, {error:"Canonical target is unready. See /readyz."}); return; }
    const response = await execute({schema,document, contextValue:{
      executionContext:driver, sessionConfig:{database:db,defaultAccessMode:neo4j.session.READ},
      jwt:{sub:"canonical-jensen-public"}, transaction:{timeout:5000,metadata:{operation:"JensenEvidence"}}
    }});
    write(res, response.errors ? 502 : 200, response);
  } catch (error) {
    console.error(error.message);
    if (!res.headersSent) write(res, 500, {error:"Local fixture read failed."});
  }
});
server.headersTimeout = 12000;
server.requestTimeout = 15000;
server.listen(7494, "127.0.0.1", () => console.log("Jensen GraphQL listening at http://127.0.0.1:7494/evidence"));
for (const signal of ["SIGTERM", "SIGINT"]) {
  process.once(signal, () => server.close(async () => { await driver.close(); process.exit(0); }));
}
