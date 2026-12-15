import assert from "node:assert/strict";
import { cpSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { loadPinnedRelease } from "../../../../../packages/kg-ops/dist/release-adapter.js";
import { WriteSchema } from "../../../../../packages/kg-ops/dist/write/release-model.js";
import { planOffline } from "../../../../../packages/kg-ops/dist/write/offline.js";
import { generate } from "../../../../../scripts/release/generate.mjs";
import { verifyReleaseDir } from "../../../../../scripts/release/pin.mjs";
import { YAML, writeTree } from "../../../../../scripts/release/lib/common.mjs";

const root = fileURLToPath(new URL("../../../../../", import.meta.url));
const expectedPin = "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1";
const source = join(root, "schema/source/biotech-schema-v2.3.0");
const destination = ".scratch/canonical-jensen/schema-review-candidate";
const candidate = join(root, destination);
const proposedId = "biotech-schema-v2.4.0-review.jensen.1";
const read = path => readFileSync(path, "utf8");
const json = path => JSON.parse(read(path));
const pinned = loadPinnedRelease({dir: source});
assert.equal(pinned.schemaReleaseDigest, expectedPin);
const base = verifyReleaseDir(source);
assert.deepEqual(base.errors, []);
assert.equal(base.schemaReleaseDigest, expectedPin);
const fixture = json(fileURLToPath(new URL("../../trial-inspection/graph-design-2026-12-02/jensen.json", import.meta.url)));
assert.equal(fixture.release, expectedPin);

const added = {
  OutcomePriority: ["UNDETERMINED", "The available evidence does not establish this source's declared priority for this outcome."],
  AnalysisKind: ["UNDETERMINED", "The available evidence does not establish this source's confirmatory classification. This value does not assert a post hoc or exploratory analysis."],
  ComparisonKind: ["TIME_EFFECT_ACROSS_ARMS", "A change over time across treatment arms as reported by the source. The reference is a timepoint, without a designated comparator arm."],
};

mkdirSync(candidate, {recursive: true});
cpSync(source, candidate, {recursive: true});
const d3 = join(candidate, "sdl/modules/D3.graphql");
let module = read(d3);
for (const [type, [value, description]] of Object.entries(added)) {
  const declaration = `enum ${type} {`;
  assert.equal(module.split(declaration).length, 2, type);
  module = module.replace(declaration, `${declaration}\n  "${description}"\n  ${value}`);
}
const armHint = "two or more for comparisons; the reference arm is comparatorArmKey";
assert.ok(module.includes(armHint));
module = module.replace(armHint, "two or more for between-arm or across-arm time comparisons; comparatorArmKey identifies the reference arm of BETWEEN_ARM only");
const priorityHint = "each registration version and publication declaring this measure at this priority";
assert.ok(module.includes(priorityHint));
module = module.replace(priorityHint, "records stating the measure and, when established, its priority; UNDETERMINED records support the measure only");
writeFileSync(d3, module);
const configPath = join(candidate, "release-source.yaml");
const config = YAML.parse(read(configPath));
const parentRelease = { releaseId: pinned.releaseId, schemaDigest: pinned.schemaDigest,
  contentTreeDigest: base.release.identities.contentTreeDigest, schemaReleaseDigest: expectedPin };
const description = "Offline D3 Jensen review candidate. Two explicit undetermined classifications and one time-over-arms contrast.";
const reviewBaseCommit = "87e2c3c58d1b5a8832fabc347bc764d68a47fbee";
Object.assign(config, {
  releaseId: proposedId, version: "2.4.0-review.jensen.1", createdAt: "2026-12-02T00:00:00.000Z",
  sdlHeaderReleaseId: proposedId, parentRelease, description, releaseNotes: [description],
  provenance: { sourceRepository: "biotech-knowledge-services", sourcePath: destination, bksCommit: reviewBaseCommit,
    bksCommitRule: "Base checkout for the first rehearsal; the content-tree digest identifies the draft.",
    initializedFrom: {releaseId: pinned.releaseId, path: base.release.sourceRevision.sourcePath, schemaReleaseDigest: expectedPin} },
  decisionLedger: {source: destination + "/decisions/DECISIONS.md", input: "Inherited decisions and unapproved review candidate JENSEN-D3."}
});
writeFileSync(configPath, YAML.stringify(config));
const compatPath = join(candidate, "rules/compatibility.yaml");
const compat = YAML.parse(read(compatPath));
compat.releaseId = proposedId;
compat.readCompatibility = {sdlBytesChanged: true, changeClass: "minor-additive",
  rule: "The three new output enum values require review of exhaustive reader switches. Existing data remains representable. Candidate has no release approval.",
  ddlDelta: "No physical constraint or index changes proposed."};
writeFileSync(compatPath, YAML.stringify(compat));
const decisions = join(candidate, "decisions/DECISIONS.md");
writeFileSync(decisions, read(decisions) + "\n## JENSEN-D3 candidate under review\n\n" + description + "\n");
writeFileSync(join(candidate,"README.md"), "# Jensen D3 rehearsal\n\n" + description + "\n");

const first = await generate(candidate);
assert.deepEqual(first.problems, []);
writeTree(candidate, first.out);
const checked = verifyReleaseDir(candidate);
assert.deepEqual(checked.errors, []);
const second = await generate(candidate);
assert.equal(second.schemaReleaseDigest, first.schemaReleaseDigest);
const baseline = new WriteSchema(pinned);
const draft = new WriteSchema(loadPinnedRelease({dir: candidate}));
const promoted = new WriteSchema(loadPinnedRelease({dir: join(root, "schema/source/biotech-schema-v2.4.0")}));
assert.equal(draft.schemaReleaseDigest, checked.schemaReleaseDigest);
assert.deepEqual(draft.release.ddl.statements, baseline.release.ddl.statements);
assert.deepEqual(promoted.release.ddl.statements, baseline.release.ddl.statements);
const d3Catalog = "query-catalog/sources/patterns-by-question/D3.md";
const treatmentQuery = read(join(candidate, d3Catalog)).split("// @id Q-D3-04")[1].split("// @id ")[0];
assert.ok(treatmentQuery.includes("r.comparisonKind = 'BETWEEN_ARM'"));
assert.equal(read(join(candidate, d3Catalog)), read(join(source, d3Catalog)));

function subjectPlan(schema, nodeType, name, properties) {
  const intent = {
    schemaVersion: "biotech-knowledge-intent.v2", intentId: "jensen-schema-review",
    pins: {schemaReleaseDigest: schema.schemaReleaseDigest, policyVersion: "bks-admission-policy/v1"},
    context: {activityKind: "RESEARCH", actor: {kind: "agent", id: "schema-review"},
      run: {system: "schema-review", runId: "jensen-d3"}},
    basis: {creationOnly: {reason: "Isolated schema compatibility probe"}},
    subjects: [{ref: "probe", mode: "new", nodeType, name, properties}],
    proposals: [{proposalId: "describe-probe", kind: "node.upsert", subjectRef: "probe", properties: {}}]
  };
  const options = {plannedAt: config.createdAt,
    principal: {principalId: "review", applicationId: "review", tenantId: "review", installationId: "offline", grants: []}};
  const {plan} = planOffline(schema, intent, options);
  const [subject] = plan.subjects;
  return {disposition: subject.disposition, reasons: subject.reasons};
}

const cases = [];
function probe(id, nodeType, name, props, expectedBefore, expectedAfter) {
  const before = subjectPlan(baseline, nodeType, name, props);
  const after = subjectPlan(draft, nodeType, name, props);
  assert.deepEqual(subjectPlan(promoted, nodeType, name, props), after, id + " promoted");
  assert.equal(before.disposition, expectedBefore, id + " before " + JSON.stringify(before));
  assert.equal(after.disposition, expectedAfter, id + " after " + JSON.stringify(after));
  cases.push({id, nodeType, name, input: props, before, after});
}

for (const id of ["blood-nad", "muscle-nad", "muscle-injury", "strength"]) {
  const row = fixture.results.find(r => r.id === id);
  const acrossTime = row.id === "muscle-injury";
  assert.equal(row.contrast, acrossTime ? "change after injury over time" : "between arms");
  const props = {resultKind: "OTHER", analysisKind: "UNDETERMINED",
    comparisonKind: acrossTime ? "TIME_EFFECT_ACROSS_ARMS" : "BETWEEN_ARM",
    statisticalConclusion: "NOT_REPORTED"};
  if (!acrossTime) props.comparatorArmKey = "placebo";
  probe(id, "StudyResult", row.measure + " " + row.figurePanel, props, "conflict", "create");
}
for (const [measure, priority, before] of [
  ["whole blood NAD+", "UNDETERMINED", "conflict"],
  ["bulk skeletal muscle NAD+", "UNDETERMINED", "conflict"],
  ["registry strength measurement", "SECONDARY", "create"]
]) {
  probe("priority-" + measure, "OutcomeDefinition", measure,
    {measureKind: priority === "SECONDARY" ? "PERFORMANCE_OUTCOME" : "BIOMARKER", outcomeKey: measure, priority},
    before, "create");
}
const original = {resultKind: "OTHER", analysisKind: "EXPLORATORY", comparisonKind: "BETWEEN_ARM",
  statisticalConclusion: "NOT_REPORTED", comparatorArmKey: "control"};
probe("historical-positive-control", "StudyResult", "Synthetic explicitly exploratory comparison", original, "create", "create");
probe("invalid-enum-control", "StudyResult", "Synthetic invalid enum",
  {...original, analysisKind: "UNREGISTERED_VALUE"}, "conflict", "conflict");

console.log(JSON.stringify({mode: "offline subject creation only; resultKind and statisticalConclusion are synthetic control values",
  originalRelease: pinned.releaseId,
  sourceSnapshot: fixture.locators.chemistry.snapshot, baseReleaseDigest: expectedPin,
  candidateRelease: draft.releaseId, candidateDigest: draft.schemaReleaseDigest,
  promotedRelease: promoted.releaseId, promotedDigest: promoted.schemaReleaseDigest,
  proposedEnums: added, verification: "candidate regenerated identically; bundle verified; physical DDL statements equal; Q-D3-04 retains BETWEEN_ARM filter",
  cases}, null, 2));
