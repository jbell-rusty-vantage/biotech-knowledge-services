#!/usr/bin/env node
// Graph-only re-stamp: move an installed biotech graph from the pinned release's parent to the pinned release
// when, and only when, the release declares the change minor-additive. Owner decision 2026-11-23 (John): install
// biotech-schema-v2.3.0 on the disposable biotech graph without the wipe path (which also resets biotech-db schemas).
//
//   node scripts/graph-restamp.mjs --confirm-graph <host> --backup <export dir> [--apply]
//
// Without --apply it is a dry run: it reports the latest marker, the gate verdict and the writer DDL names missing.
// With --apply it runs the release DDL (idempotent, IF NOT EXISTS) and appends a KsReleaseMarker for the pinned release.
// Gates, all required:
//   1. --confirm-graph equals the host of BKS_BIOTECH_GRAPH_URI (no accidental target).
//   2. --backup names a bks-graph-export.v1 directory (scripts/migration/export-graph.mjs) of this graph whose
//      manifest exists; the export digest is recorded in the receipt.
//   3. compatibility.json readCompatibility.changeClass === "minor-additive".
//   4. The graph's latest KsReleaseMarker is exactly compatibility.parentRelease (releaseId + schemaReleaseDigest).
// Existing content is kept: a minor-additive release keeps every parent-valid node and edge valid.
// Credentials come from .env (BKS_BIOTECH_GRAPH_URI / _USERNAME / _PASSWORD) and are never printed.
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const argv = process.argv.slice(2);
const opt = (name) => {
  const i = argv.indexOf(`--${name}`);
  return i >= 0 ? argv[i + 1] : undefined;
};
const apply = argv.includes("--apply");
const refuse = (code, detail) => {
  console.log(JSON.stringify({ ok: false, code, detail }, null, 2));
  process.exit(2);
};

if (existsSync(join(ROOT, ".env"))) {
  for (const line of readFileSync(join(ROOT, ".env"), "utf8").split(/\r?\n/)) {
    const m = /^([A-Z0-9_]+)=(.*)$/.exec(line);
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^"|"$/g, "");
  }
}
const uri = process.env.BKS_BIOTECH_GRAPH_URI;
const user = process.env.BKS_BIOTECH_GRAPH_USERNAME ?? "neo4j";
const password = process.env.BKS_BIOTECH_GRAPH_PASSWORD;
if (!uri || !password) refuse("GRAPH_CREDENTIALS_MISSING", "BKS_BIOTECH_GRAPH_URI and BKS_BIOTECH_GRAPH_PASSWORD");
const host = new URL(uri).hostname;
if (opt("confirm-graph") !== host) refuse("TARGET_NOT_CONFIRMED", `pass --confirm-graph ${host}`);

const backupDir = opt("backup") ? resolve(opt("backup")) : null;
if (!backupDir || !existsSync(join(backupDir, "manifest.json"))) refuse("BACKUP_REQUIRED", "--backup <bks-graph-export.v1 directory with manifest.json>");
const backup = JSON.parse(readFileSync(join(backupDir, "manifest.json"), "utf8"));

const pin = JSON.parse(readFileSync(join(ROOT, "schema/pinned/PIN.json"), "utf8"));
const compat = JSON.parse(readFileSync(join(ROOT, "schema/pinned/release/compatibility.json"), "utf8"));
if (compat.readCompatibility?.changeClass !== "minor-additive") refuse("RELEASE_NOT_ADDITIVE", compat.readCompatibility?.changeClass);
const parent = compat.parentRelease;

const kg = await import(pathToFileURL(join(ROOT, "packages/kg-ops/dist/index.js")).href);
const schema = kg.writeSchema();
if (schema.releaseId !== pin.releaseId || schema.schemaReleaseDigest !== pin.schemaReleaseDigest) refuse("KG_OPS_DIST_STALE", `${schema.releaseId}; run pnpm build`);

const client = new kg.GraphClient({ uri, username: user, password, database: process.env.BKS_BIOTECH_GRAPH_DATABASE ?? "neo4j" });
const receipt = { format: "bks-graph-restamp.v1", startedAt: new Date().toISOString(), host, apply, backup: { dir: backupDir, exportDigest: backup.exportDigest }, from: parent, to: { releaseId: pin.releaseId, schemaReleaseDigest: pin.schemaReleaseDigest, ddlDigest: pin.ddlDigest } };
try {
  await client.verify();
  const markers = async () => {
    const rows = await client.read(async (tx) => (await tx.run("MATCH (m:KsReleaseMarker) RETURN m.releaseId AS releaseId, m.schemaReleaseDigest AS schemaReleaseDigest, m.ddlDigest AS ddlDigest, toString(m.installedAt) AS installedAt")).records.map((r) => r.toObject()));
    const t = (r) => (r.installedAt ? Date.parse(r.installedAt) : Number.NEGATIVE_INFINITY);
    const max = Math.max(...rows.map(t));
    return rows.filter((r) => t(r) === max);
  };
  const missingDdl = async () => {
    const present = await client.read(async (tx) => {
      const c = (await tx.run("SHOW CONSTRAINTS YIELD name RETURN collect(name) AS n")).records[0].get("n");
      const i = (await tx.run("SHOW INDEXES YIELD name, state WHERE state = 'ONLINE' RETURN collect(name) AS n")).records[0].get("n");
      return new Set([...c, ...i]);
    });
    return kg.writerDdlNames(schema).filter((n) => !present.has(n));
  };
  const counts = await client.read(async (tx) => (await tx.run("MATCH (n) WITH count(n) AS nodes MATCH ()-[r]->() RETURN nodes, count(r) AS rels")).records[0].toObject());
  receipt.content = { nodes: Number(counts.nodes), relationships: Number(counts.rels) };
  const latest = await markers();
  receipt.latestMarkerBefore = latest;
  if (latest.length === 1 && latest[0].schemaReleaseDigest === pin.schemaReleaseDigest) {
    receipt.result = "already-current";
  } else {
    if (latest.length !== 1) refuse("MARKER_AMBIGUOUS", latest);
    if (latest[0].releaseId !== parent.releaseId || latest[0].schemaReleaseDigest !== parent.schemaReleaseDigest) refuse("NOT_PARENT_RELEASE", { latest: latest[0], parent });
    receipt.missingDdlBefore = (await missingDdl()).length;
    if (apply) {
      receipt.ensure = await kg.ensureOperationalState(client, schema, { phase: "all" });
      await kg.installReleaseMarker(client, { releaseId: pin.releaseId, schemaReleaseDigest: pin.schemaReleaseDigest, ddlDigest: pin.ddlDigest }, `graph-restamp-${receipt.startedAt}`, pin.ddlDigest);
      const after = await markers();
      receipt.latestMarkerAfter = after;
      const verdict = kg.releaseMarkerVerdict(after, { releaseId: pin.releaseId, schemaReleaseDigest: pin.schemaReleaseDigest, ddlDigest: pin.ddlDigest });
      receipt.missingDdlAfter = (await missingDdl()).length;
      if (verdict || receipt.missingDdlAfter) refuse("RESTAMP_VERIFY_FAILED", { verdict, missing: receipt.missingDdlAfter });
      receipt.result = "restamped";
    } else receipt.result = "dry-run-ok";
  }
} finally {
  await client.close();
}
receipt.finishedAt = new Date().toISOString();
const outDir = join(ROOT, "runs/release-v2/custody/restamps");
mkdirSync(outDir, { recursive: true });
const file = join(outDir, `${receipt.startedAt.replace(/[:.]/g, "")}-${apply ? "apply" : "dry-run"}.json`);
writeFileSync(file, JSON.stringify(receipt, null, 2));
console.log(JSON.stringify({ ok: true, receipt: file, result: receipt.result, content: receipt.content, missingDdlBefore: receipt.missingDdlBefore, missingDdlAfter: receipt.missingDdlAfter, latestMarkerBefore: receipt.latestMarkerBefore?.[0]?.releaseId, latestMarkerAfter: receipt.latestMarkerAfter?.[0]?.releaseId }, null, 2));
