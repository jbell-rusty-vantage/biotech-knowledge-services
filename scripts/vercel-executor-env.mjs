#!/usr/bin/env node
// Builds and pushes the hosted executor's environment (Vercel project bks-executor) from custody and BellLabs/.secrets.
//   node scripts/vercel-executor-env.mjs [--push]      (without --push: prints variable names and principals only)
// Sources: runs/release-v2/custody/s9/secrets/executor-production.env (witness/verifier keys, read bindings,
// existing production principals), BellLabs/.secrets/biotech-graph.env (graph credentials),
// BellLabs/.secrets/bks-executor.env (tokens for eve-graph-steward, coordinator, eve-graph-planner, eve-cypher).
// Every principal uses the graph's installation belllabs-prod/biotech/bks. Values are never printed.
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const SECRETS = resolve(ROOT, "../../.secrets");
const parse = (p) => Object.fromEntries(readFileSync(p, "utf8").split(/\r?\n/).filter((l) => /^[A-Z0-9_]+=/.test(l)).map((l) => [l.slice(0, l.indexOf("=")), l.slice(l.indexOf("=") + 1).replace(/^"|"$/g, "")]));
const prod = parse(join(ROOT, "runs/release-v2/custody/s9/secrets/executor-production.env"));
const graph = parse(join(SECRETS, "biotech-graph.env"));
const tok = parse(join(SECRETS, "bks-executor.env"));
const sha = (t) => createHash("sha256").update(t).digest("hex");
const base = { installationId: "belllabs-prod", applicationId: "biotech", tenantId: "bks" };
const tokens = [
  ...JSON.parse(prod.BKS_EXECUTOR_TOKENS),
  { tokenSha256: sha(tok.BKS_EXECUTOR_READER_TOKEN), role: "reader", principalId: "eve-graph-steward", class: "agent", ...base, grants: ["read.internal"] },
  { tokenSha256: sha(tok.BKS_EXECUTOR_WRITER_TOKEN), role: "writer", principalId: "coordinator", class: "operator", ...base },
  { tokenSha256: sha(tok.BKS_EXECUTOR_PLANNER_TOKEN), role: "writer", principalId: "eve-graph-planner", class: "agent", ...base },
  // Direct Cypher arm (John 2026-11-24): reads and writes; deletes roll back unless allowDeletes, which eve gates on owner approval.
  { tokenSha256: sha(tok.BKS_EXECUTOR_CYPHER_TOKEN), role: "admin", principalId: "eve-cypher", class: "agent", ...base },
];
const env = {
  BKS_TARGET: "production",
  BKS_ENABLE_BASELINE_TOOLS: "1",
  BKS_RELEASE_RUNS_DIR: "/tmp/bks-runs",
  BKS_BIOTECH_GRAPH_URI: graph.BIOTECH_GRAPH_URI,
  BKS_BIOTECH_GRAPH_USERNAME: graph.BIOTECH_GRAPH_USERNAME,
  BKS_BIOTECH_GRAPH_PASSWORD: graph.BIOTECH_GRAPH_PASSWORD,
  BKS_BIOTECH_GRAPH_DATABASE: "neo4j",
  BKS_WITNESS_ISSUER: prod.BKS_WITNESS_ISSUER,
  BKS_WITNESS_ISSUER_KEYS: prod.BKS_WITNESS_ISSUER_KEYS,
  BKS_VERIFIER_ISSUER_KEYS: prod.BKS_VERIFIER_ISSUER_KEYS,
  BKS_EXECUTOR_TOKENS: JSON.stringify(tokens),
  ...Object.fromEntries(["BKS_READ_BINDINGS", "BKS_READER_PUBLIC_URI", "BKS_READER_PUBLIC_USERNAME", "BKS_READER_PUBLIC_PASSWORD", "BKS_READER_INTERNAL_URI", "BKS_READER_INTERNAL_USERNAME", "BKS_READER_INTERNAL_PASSWORD"].map((k) => [k, prod[k]])),
};
console.log("principals:", tokens.map((t) => `${t.principalId}/${t.role}`).join(", "));
console.log("variables:", Object.keys(env).join(", "));
if (process.argv.includes("--push")) {
  const cwd = join(ROOT, "deploy/vercel-executor");
  for (const [k, v] of Object.entries(env)) {
    if (!v) throw new Error(`${k} is empty`);
    execFileSync("vercel", ["env", "add", k, "production", "--sensitive", "--force"], { input: v, cwd, stdio: ["pipe", "ignore", "pipe"], shell: true });
  }
  console.log(`pushed ${Object.keys(env).length} variables; now run: cd deploy/vercel-executor && vercel deploy --prod --yes`);
}
