import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { GraphClient, ensureOperationalState, installReleaseMarker, writeSchema, writerDdlNames } from "../../../../packages/kg-ops/dist/index.js";

export const scratch = new URL("../../../../.scratch/canonical-jensen/", import.meta.url);
export const pin = JSON.parse(readFileSync(new URL("../../../../schema/pinned/PIN.json", import.meta.url)));
export function connect() {
  const auth = readFileSync(new URL("neo4j-auth.txt", scratch), "utf8").trim();
  assert.match(auth, /^neo4j\/[0-9a-f]{48}$/i);
  return new GraphClient({ uri: "bolt://127.0.0.1:7693", username: "neo4j", password: auth.slice(6), database: "neo4j" });
}
export const schema = writeSchema();
export async function rows(graph, cypher, params = {}) {
  return graph.read(async tx => (await tx.run(cypher, params)).records.map(row => row.toObject()));
}
export async function requireMarker(graph) {
  const markers = await rows(graph, "MATCH (m:KsReleaseMarker) WITH max(m.installedAt) AS latest MATCH (m:KsReleaseMarker {installedAt:latest}) RETURN m.releaseId AS releaseId, m.schemaReleaseDigest AS schemaReleaseDigest, m.ddlDigest AS ddlDigest, m.migrationRunId AS installation");
  assert.equal(markers.length, 1, "A unique latest Jensen release marker is required");
  assert.equal(markers[0].installation, "canonical-jensen-local");
  assert.equal(markers[0].releaseId, pin.releaseId);
  assert.equal(markers[0].schemaReleaseDigest, pin.schemaReleaseDigest);
  assert.equal(markers[0].ddlDigest, pin.ddlDigest);
  return markers[0];
}
export async function install(graph) {
  assert.equal(schema.schemaReleaseDigest, pin.schemaReleaseDigest);
  assert.equal(pin.releaseId, "biotech-schema-v2.4.0");
  const existing = await rows(graph, "MATCH (m:KsReleaseMarker) RETURN m LIMIT 1");
  if (!existing.length) {
    const data = await rows(graph, "MATCH (n) WHERE NOT n:KsWriteFence AND NOT n:KsRevocationFence RETURN count(n) AS n");
    assert.equal(Number(data[0].n), 0, "Target contains unmarked domain data");
    await ensureOperationalState(graph, schema, { phase: "all" });
    await installReleaseMarker(graph, pin, "canonical-jensen-local", pin.ddlDigest);
  }
  const marker = await requireMarker(graph);
  return {marker, ...await verifyWriterDdl(graph)};
}
export async function verifyWriterDdl(graph) {
  const constraints = await rows(graph, "SHOW CONSTRAINTS YIELD name RETURN name");
  const online = await rows(graph, "SHOW INDEXES YIELD name,state WHERE state='ONLINE' RETURN name");
  const installed = new Set([...constraints, ...online].map(row => row.name));
  const missing = writerDdlNames(schema).filter(name => !installed.has(name));
  assert.deepEqual(missing, []);
  return {constraints: constraints.length, onlineIndexes: online.length, missing};
}
