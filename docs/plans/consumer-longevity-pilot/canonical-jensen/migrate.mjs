// Install the additive 2.4 marker on the dedicated Jensen volume and prove the data delta.
import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
import {existsSync, readFileSync, writeFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {installReleaseMarker} from "../../../../packages/kg-ops/dist/index.js";
import {canonical} from "../../../../scripts/migration/lib/common.mjs";
import {connect, pin, requireMarker, rows, schema, scratch, verifyWriterDdl} from "./graph.mjs";

const root = new URL("../../../../", import.meta.url);
const custody = new URL("migration-v2.4.0/", scratch);
const json = url => JSON.parse(readFileSync(url, "utf8"));
const sha256 = data => createHash("sha256").update(data).digest("hex");
const compatibility = json(new URL("schema/pinned/release/compatibility.json", root));
const parent = compatibility.parentRelease;
const oldManifest = json(new URL("schema/source/biotech-schema-v2.3.0/release.json", root));
assert.equal(pin.releaseId, "biotech-schema-v2.4.0");
assert.equal(parent.releaseId, "biotech-schema-v2.3.0");
assert.equal(compatibility.readCompatibility.changeClass, "minor-additive");
assert.equal(schema.schemaReleaseDigest, pin.schemaReleaseDigest);
function physicalDdl(path, expectedRelease) {
  const {releaseId, schemaDigest, ...physical} = json(new URL(path, root));
  assert.equal(releaseId, expectedRelease.releaseId);
  assert.equal(schemaDigest, expectedRelease.schemaDigest);
  return physical;
}
const physical = physicalDdl("schema/pinned/release/ddl/ddl.json", pin);
assert.deepEqual(physical, physicalDdl("schema/source/biotech-schema-v2.3.0/ddl/ddl.json", parent));

function backup(stage, allowNew) {
  const dir = new URL(stage + "/", custody);
  if (!existsSync(new URL("manifest.json", dir))) {
    assert.ok(allowNew, "The parent graph export is required for migration recovery");
    const auth = readFileSync(new URL("neo4j-auth.txt", scratch), "utf8").trim();
    assert.match(auth, /^neo4j\/[0-9a-f]{48}$/i);
    execFileSync(process.execPath, ["scripts/migration/export-graph.mjs", "--out", fileURLToPath(dir), "--label", "canonical-jensen-" + stage], {
      cwd:root, stdio:"inherit", env:{...process.env, BKS_EXPORT_URI:"bolt://127.0.0.1:7693", BKS_EXPORT_DATABASE:"neo4j",
        BKS_EXPORT_USERNAME:"neo4j", BKS_EXPORT_PASSWORD:auth.slice(6)}
    });
  }
  const manifest = json(new URL("manifest.json", dir));
  assert.equal(manifest.format, "bks-graph-export.v1");
  assert.equal(manifest.source.host, "127.0.0.1");
  assert.equal(manifest.source.database, "neo4j");
  for (const [name, metadata] of Object.entries(manifest.files)) {
    const data = readFileSync(new URL(name, dir));
    assert.equal(sha256(data), metadata.sha256);
    assert.equal(data.length, metadata.bytes);
  }
  const files = Object.fromEntries(Object.entries(manifest.files).map(([name, {sha256, bytes}]) => [name, {sha256, bytes}]));
  assert.equal(manifest.exportDigest, "sha256:" + sha256(canonical({format:manifest.format,files})));
  const nodes = readFileSync(new URL("nodes.jsonl", dir), "utf8").trim().split(/\r?\n/).map(JSON.parse);
  return {manifest, nodes};
}
const graph = connect();
try {
  const history = await rows(graph, "MATCH (m:KsReleaseMarker) RETURN m.releaseId AS id, m.schemaReleaseDigest AS digest, m.ddlDigest AS ddl, m.migrationRunId AS run ORDER BY m.installedAt");
  assert.ok(history.length === 1 || history.length === 2);
  assert.deepEqual(history[0], {id:parent.releaseId, digest:parent.schemaReleaseDigest, ddl:oldManifest.identities.ddlDigest, run:"canonical-jensen-local"});
  const pending = history.length === 1;
  const before = backup("before", pending);
  const [database] = await rows(graph, "CALL db.info() YIELD id RETURN id");
  assert.equal(database.id, before.manifest.source.dbInfo[0].id);
  const ddl = await verifyWriterDdl(graph);
  if (pending) {
    const markers = before.nodes.filter(n => n.labels.includes("KsReleaseMarker"));
    assert.equal(markers.length, 1);
    assert.equal(markers[0].properties.schemaReleaseDigest, parent.schemaReleaseDigest);
    const fence = before.nodes.find(n => n.labels.includes("KsWriteFence")).properties;
    const [live] = await rows(graph, "MATCH (f:KsWriteFence {id:'canonical'}) RETURN f.graphRevision AS revision, f.lockSeq AS seq");
    assert.equal(Number(live.revision), Number(fence.graphRevision.v));
    assert.equal(Number(live.seq), Number(fence.lockSeq.v));
    // Every DDL instruction and requirement is identical, and the installed DDL just passed.
    await installReleaseMarker(graph, pin, "canonical-jensen-local", pin.ddlDigest);
  }
  const marker = await requireMarker(graph);
  const after = backup("after", true);
  assert.equal(after.manifest.schemaDigest, before.manifest.schemaDigest);
  assert.deepEqual(after.manifest.files["relationships.jsonl"], before.manifest.files["relationships.jsonl"]);
  const remaining = new Map(after.nodes.map(n => [n.elementId, n]));
  for (const original of before.nodes) {
    const current = remaining.get(original.elementId);
    assert.ok(current, "Missing original node " + original.elementId);
    const expected = structuredClone(original);
    if (expected.labels.includes("KsWriteFence")) {
      expected.properties.lockSeq.v = String(BigInt(expected.properties.lockSeq.v) + 1n);
    }
    assert.deepEqual(current, expected);
    remaining.delete(original.elementId);
  }
  assert.equal(remaining.size, 1);
  const [added] = remaining.values();
  assert.deepEqual(added.labels, ["KsReleaseMarker"]);
  assert.equal(added.properties.schemaReleaseDigest, pin.schemaReleaseDigest);
  assert.equal(added.properties.ddlDigest, pin.ddlDigest);
  const proof = {from:parent.releaseId, to:marker, physicalDdlStatements:physical.statements.length, ...ddl,
    preexistingNodesPreserved:before.nodes.length, postMigrationNodes:after.nodes.length,
    relationshipsByteIdentical:before.manifest.files["relationships.jsonl"].lines,
    beforeExport:before.manifest.exportDigest, afterExport:after.manifest.exportDigest,
    physicalSchemaDigest:before.manifest.schemaDigest, historicalFenceLockSequenceDelta:1};
  writeFileSync(new URL("parity.json", custody), JSON.stringify(proof, null, 2));
  console.log(JSON.stringify(proof,null,2));
} finally {await graph.close();}
