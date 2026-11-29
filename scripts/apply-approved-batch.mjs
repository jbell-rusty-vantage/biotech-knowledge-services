#!/usr/bin/env node
// Apply an owner-approved batch of biotech-knowledge-intent.v2 files to the biotech graph.
// Owner decision 2026-11-23 (John): every intent batch is approved by John, then a witness from the
// lead-operated issuer (runs/release-v2/custody/s9/issue-witness.mjs) admits it. Agents never admit their own effects.
//
//   BKS_TARGET=production node scripts/apply-approved-batch.mjs --approval <approval.json> [--apply]
//
// approval.json (bks-batch-approval.v1):
//   { "format": "bks-batch-approval.v1", "batchId": "r2dx-b1", "approvedBy": "John", "approvedAt": "<iso>",
//     "intentsDir": "<dir>", "intents": [{ "file": "insidetracker.intent.json", "sha256": "<hex of the file bytes>" }] }
// Every listed file must exist with exactly the approved bytes (tamper check) or nothing runs.
// Without --apply: plan each intent as lead-ops and report outcomes (writes nothing to the graph).
// With --apply: for each applicable plan, issue a witness (45 s lifetime) and apply at once, then verify effects.
// Runs the executor bundle built by scripts/build-vercel-executor.mjs (the same code the hosted executor serves).
// Receipts: runs/release-v2/custody/batches/<batchId>/.
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { hasRecordedOwnerApproval } from "./owner-batch-approval.mjs";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const argv = process.argv.slice(2);
const opt = (n) => (argv.indexOf(`--${n}`) >= 0 ? argv[argv.indexOf(`--${n}`) + 1] : undefined);
const doApply = argv.includes("--apply");
const fail = (code, detail) => {
  console.log(JSON.stringify({ ok: false, code, detail }, null, 2));
  process.exit(2);
};
const parseEnv = (p) =>
  Object.fromEntries(
    readFileSync(p, "utf8")
      .split(/\r?\n/)
      .filter((l) => /^[A-Z0-9_]+=/.test(l))
      .map((l) => [l.slice(0, l.indexOf("=")), l.slice(l.indexOf("=") + 1).replace(/^"|"$/g, "")]),
  );

const approvalPath = opt("approval");
if (!approvalPath) fail("APPROVAL_REQUIRED", "--approval <bks-batch-approval.v1 json>");
const approval = JSON.parse(readFileSync(approvalPath, "utf8"));
if (approval?.format !== "bks-batch-approval.v1" || !approval.batchId || !hasRecordedOwnerApproval(approval)) {
  fail("APPROVAL_INVALID", "expected a batch ID, John's recorded approval and an ISO timestamp with timezone");
}
if (!/^[a-z0-9][a-z0-9-]{2,40}$/.test(approval.batchId)) fail("APPROVAL_INVALID", "batchId must be lowercase kebab");
const intents = approval.intents.map(({ file, sha256 }) => {
  const path = resolve(approval.intentsDir, file);
  if (!existsSync(path)) fail("INTENT_MISSING", file);
  const bytes = readFileSync(path);
  const got = createHash("sha256").update(bytes).digest("hex");
  if (got !== sha256) fail("INTENT_NOT_AS_APPROVED", { file, approved: sha256, actual: got });
  return { file, path, intent: JSON.parse(bytes.toString("utf8")) };
});

const secrets = join(ROOT, "runs/release-v2/custody/s9/secrets");
const prod = parseEnv(join(secrets, "executor-production.env"));
const local = existsSync(join(ROOT, ".env")) ? parseEnv(join(ROOT, ".env")) : {};
const clients = JSON.parse(readFileSync(join(secrets, "executor-client-tokens.json"), "utf8"));
Object.assign(process.env, {
  BKS_BIOTECH_GRAPH_URI: local.BKS_BIOTECH_GRAPH_URI,
  BKS_BIOTECH_GRAPH_USERNAME: local.BKS_BIOTECH_GRAPH_USERNAME,
  BKS_BIOTECH_GRAPH_PASSWORD: local.BKS_BIOTECH_GRAPH_PASSWORD,
  BKS_BIOTECH_GRAPH_DATABASE: local.BKS_BIOTECH_GRAPH_DATABASE ?? "neo4j",
  BKS_EXECUTOR_TOKENS: prod.BKS_EXECUTOR_TOKENS,
  BKS_WITNESS_ISSUER: prod.BKS_WITNESS_ISSUER,
  BKS_WITNESS_ISSUER_KEYS: prod.BKS_WITNESS_ISSUER_KEYS,
  BKS_VERIFIER_ISSUER_KEYS: prod.BKS_VERIFIER_ISSUER_KEYS,
});
if (process.env.BKS_TARGET !== "production") fail("TARGET_NOT_CONFIRMED", "run with BKS_TARGET=production for the Aura graph");
const bundle = join(ROOT, "deploy/vercel-executor/packages/schema-workspace/dist/executor.mjs");
if (!existsSync(bundle)) fail("BUNDLE_MISSING", "run scripts/build-vercel-executor.mjs first");
const { GET, POST } = await import(pathToFileURL(bundle).href);
const token = clients["lead-ops"].token;
const call = async (method, path, body) => {
  const r = await (method === "GET" ? GET : POST)(
    new Request(`https://local/api/index.mjs?__p=${path}`, { method, headers: { "x-api-key": token, "content-type": "application/json" }, body: body ? JSON.stringify(body) : undefined }),
  );
  return { status: r.status, body: await r.json().catch(() => ({})) };
};

const out = join(ROOT, "runs/release-v2/custody/batches", approval.batchId);
mkdirSync(out, { recursive: true });
writeFileSync(join(out, "approval.json"), JSON.stringify(approval, null, 2));
const results = [];
let n = 0;
for (const { file, intent } of intents) {
  n += 1;
  const planned = await call("POST", "/kg/plan", intent);
  const base = file.replace(/\.json$/, "");
  writeFileSync(join(out, `${base}.plan.json`), JSON.stringify(planned.body, null, 2));
  const row = { file, planStatus: planned.status, outcome: planned.body.outcome ?? planned.body.code, planDigest: planned.body.planDigest };
  if (!doApply || row.outcome !== "applicable") {
    results.push(row);
    continue;
  }
  const effectKey = `ek-lead-${approval.batchId}-${String(n).padStart(2, "0")}`;
  const planFile = join(out, `${base}.plan.json`);
  const witnessFile = join(out, `${base}.witness.json`);
  execFileSync(process.execPath, [join(secrets, "..", "issue-witness.mjs"), "--plan", planFile, "--effect-key", effectKey, "--grant", "grant:lead-ops:ingestion:2026-10", "--principal", "lead-ops", "--out", witnessFile], { cwd: ROOT, stdio: ["ignore", "ignore", "inherit"] });
  const witness = JSON.parse(readFileSync(witnessFile, "utf8"));
  const plan = planned.body.plan;
  const applied = await call("POST", "/kg/apply", {
    schemaVersion: "biotech-knowledge-apply.v2",
    planRef: planned.body.planRef,
    expectedPlanDigest: planned.body.planDigest,
    intentDigest: plan.binding.intentDigest,
    intentId: plan.binding.intentId,
    effectKey,
    partialPolicy: "all",
    witness,
  });
  writeFileSync(join(out, `${base}.receipt.json`), JSON.stringify(applied.body, null, 2));
  const verified = await call("POST", "/kg/verify-effects", { effectKey });
  writeFileSync(join(out, `${base}.verify.json`), JSON.stringify(verified.body, null, 2));
  results.push({ ...row, effectKey, applyStatus: applied.status, applyOutcome: applied.body.outcome ?? applied.body.code ?? applied.body.status, verifyStatus: verified.status, verifyOk: verified.body.ok ?? verified.body.allPresent ?? null });
}
writeFileSync(join(out, doApply ? "apply-results.json" : "plan-results.json"), JSON.stringify(results, null, 2));
console.log(JSON.stringify({ ok: true, batchId: approval.batchId, apply: doApply, results }, null, 2));
process.exit(0);
