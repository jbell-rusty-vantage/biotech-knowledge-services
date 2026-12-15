import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { Kind, parse, print, validate } from "graphql";
import { buildExecutable, loadProjectionManifest, libraryVersions } from "../dist/projection.js";
import { loadConsumerSourceSdl } from "../dist/release.js";
import { sha256Digest } from "../dist/hash.js";

const fields = {
  ProductVariant: ["uid", "name", "strengthVerbatim"],
  StudyArm: ["uid", "name", "armKey", "description", "components"],
  InterventionComponent: ["uid", "name", "materialTextVerbatim", "verbatimDoseText", "scheduleText"],
  SourceLocator: ["uid", "exact", "selectorJson", "snapshot"],
  SourceSnapshot: ["uid", "contentHash", "source"],
  Source: ["uid", "canonicalUri"]
};

function sourceSubset(sdl) {
  const definitions = parse(sdl, { noLocation: true }).definitions;
  const indexed = new Map(definitions.map(d => [d.name?.value, d]));
  const requiredEnums = new Set();
  const selected = Object.entries(fields).map(([name, allow]) => {
    const original = indexed.get(name);
    assert.equal(original?.kind, Kind.OBJECT_TYPE_DEFINITION, `Missing release type ${name}`);
    const selectedFields = [...allow, "privacyClass"].map(key => {
      const field = original.fields.find(f => f.name.value === key);
      assert.ok(field, `Missing release field ${name}.${key}`);
      let named = field.type;
      while (named.type) named = named.type;
      if (indexed.get(named.name.value)?.kind === Kind.ENUM_TYPE_DEFINITION) requiredEnums.add(named.name.value);
      // Keep canonical labels, scalar types and relationship direction. This read never selects edge properties.
      const directives = field.directives.map(d => d.name.value !== "relationship" ? d : {
        ...d, arguments: d.arguments.filter(a => !["properties", "nestedOperations"].includes(a.name.value))
      });
      return { ...field, directives };
    });
    return { ...original, interfaces: [], fields: selectedFields };
  });
  for (const name of requiredEnums) selected.push(indexed.get(name));
  return print({ kind: Kind.DOCUMENT, definitions: selected });
}

export const documentText = readFileSync(new URL("evidence.graphql", import.meta.url), "utf8");
export const operationId = sha256Digest(documentText);
export async function readerBuild(driver) {
  // The fixture reader always uses the verified repository pin and cannot take deployment environment overrides.
  const source = loadConsumerSourceSdl({env: {NODE_ENV: "production"}});
  const { manifest: defaults } = loadProjectionManifest();
  const scalarCuts = Object.fromEntries(Object.entries(fields).map(([name, list]) => [
    name, list.filter(f => !["components", "snapshot", "source"].includes(f))
  ]));
  const manifest = {
    ...defaults, projectionVersion: "local-jensen.v1", omitTypes: [], omitFields: [], conditionalFields: [],
    interfaceFields: [], visibility: {...defaults.visibility, restricted: []},
    limits: {rootDefault: 8, rootMax: 16, nestedMax: 8},
    // In 7.6.3 these three custom-root return types need their read inputs for @authorization validation.
    rootQueries: {unions: {read: false}, types: Object.keys(fields).map(type => ({
      type, read: ["ProductVariant", "StudyArm", "SourceLocator"].includes(type), connection: false
    }))},
    scalarCuts: { ...defaults.scalarCuts, filter: scalarCuts, sort: scalarCuts }
  };
  const surface = sourceSubset(source.sdl) + "\n" + readFileSync(new URL("roots.graphql", import.meta.url), "utf8");
  const build = await buildExecutable(surface, manifest, {subscriptions: false, limitRequired: true}, {driver});
  const roots = Object.keys(build.schema.getQueryType().getFields()).sort();
  assert.deepEqual(roots, ["jensenArms", "jensenPanelLocators", "jensenStudiedFormulation", "productVariants", "sourceLocators", "studyArms"]);
  assert.doesNotMatch(build.printed, /@deprecated|\b[A-Za-z]+Aggregate[A-Za-z]*\b/);
  const document = parse(documentText);
  assert.deepEqual(validate(build.schema, document).map(e => e.message), []);
  // Retain only the marker and DDL metadata needed for readiness after the release bytes have been verified.
  const {mode, releaseId, schemaDigest, schemaReleaseDigest, ddl, releaseCompatibility} = source;
  return {readinessSource: {mode, releaseId, schemaDigest, schemaReleaseDigest, ddl, releaseCompatibility},
    ddlDigest: source.bundle.pin.ddlDigest, schema:build.schema, document, identity: {
    releaseId: source.releaseId, schemaReleaseDigest: source.schemaReleaseDigest,
    ...build.identity, profile: "local-jensen.v1", operationId, versions: libraryVersions(), queryRoots: roots,
    mutationRoot: Boolean(build.schema.getMutationType()), subscriptionRoot: Boolean(build.schema.getSubscriptionType()),
    excludeDeprecatedFields: build.libraryFeatures.excludeDeprecatedFields,
    sourceNodeTypes: Object.keys(fields), executableTypes: Object.keys(build.schema.getTypeMap()).length,
    executableBytes: Buffer.byteLength(build.printed), buildMs: Math.round(build.buildMs)
  }};
}
