import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { performance } from "node:perf_hooks";

const base = "http://127.0.0.1:7494";
async function request(path, options, expected = 200) {
  const response = await fetch(base + path, options);
  const data = await response.json();
  assert.equal(response.status, expected, JSON.stringify(data));
  return data;
}
const send = input => ({method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(input)});
const identity = await request("/identity");
const ready = await request("/readyz");
const operation = await request("/operation");
const fixture = JSON.parse(readFileSync(new URL("../../../docs/plans/consumer-longevity-pilot/trial-inspection/graph-design-2026-12-02/jensen.json", import.meta.url)));
const pin = JSON.parse(readFileSync(new URL("../../../schema/pinned/PIN.json", import.meta.url)));
assert.equal(ready.checks.release.installed.schemaReleaseDigest, pin.schemaReleaseDigest);
assert.equal(ready.checks.release.installed.ddlDigest, pin.ddlDigest);
assert.equal(identity.schemaReleaseDigest, pin.schemaReleaseDigest);
assert.ok(ready.ready && ready.targetMatches);
assert.equal(identity.mutationRoot, false);
assert.equal(identity.subscriptionRoot, false);
assert.ok(Object.values(identity.excludeDeprecatedFields).every(Boolean));
for (const query of ["{ productVariants(limit: 1) { uid } }", "mutation { __typename }", "subscription { __typename }"]) {
  await request("/graphql", send({query}), 400);
}
const response = await request("/graphql", send({id:operation.operationId}));
assert.ok(!response.errors);
const {jensenStudiedFormulation, jensenArms, jensenPanelLocators} = response.data;
assert.equal(jensenStudiedFormulation.length, 1, "Study variant missing");
assert.deepEqual(jensenArms.map(a => a.armKey).sort(), ["nrpt", "placebo"]);
assert.ok(jensenArms.every(a => a.components.length === 1 && a.components[0].verbatimDoseText));
const panels = jensenPanelLocators.map(locator => {
  const selector = JSON.parse(locator.selectorJson);
  const snapshot = locator.snapshot[0];
  assert.equal(selector.exact, locator.exact);
  assert.equal(snapshot.contentHash, "sha256:" + fixture.assets.article.sha256);
  assert.equal(snapshot.source[0].canonicalUri, fixture.assets.article.uri);
  return selector.panel;
}).sort();
assert.deepEqual(panels, ["3A","3B","4D"]);
const times = [];
for (let i=0; i<5; i++) {
  const before = performance.now();
  const actual = await request("/graphql", send({query:operation.document}));
  assert.deepEqual(actual, response);
  times.push(Math.round((performance.now()-before)*10)/10);
}
const after = await request("/identity");
const published = JSON.parse(readFileSync(new URL("../generated/identity.json", import.meta.url)));
console.log(JSON.stringify({profile:identity.profile, release:identity.releaseId, installed:ready.checks.release.installed.migrationRunId,
  requirementChecks:ready.checks.indexes.checked, studyVariants:jensenStudiedFormulation.length, arms:jensenArms.map(a=>a.armKey), panels,
  rejected:["uncatalogued read", "mutation", "subscription"], executableBytes:identity.executableBytes,
  fullProductPrintedBytes:published.executable.bytes, library:identity.versions["@neo4j/graphql"], startupToHandlerMs:identity.startupToHandlerMs,
  buildMs:identity.buildMs, rssMiBAtProbe:after.rssMiB, peakRssMiB:after.processPeakRssMiB,
  queryMsSequential:times, executableGraphqlDigest:identity.executableGraphqlDigest, operationId:operation.operationId},null,2));
