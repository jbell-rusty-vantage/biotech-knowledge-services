import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";

const container = "eve-r3-catalog-db";
const configuration = execFileSync("docker", ["inspect","--format","{{.HostConfig.NetworkMode}} {{.Config.Image}}",container],{encoding:"utf8"}).trim();
assert.equal(configuration,"eve-r3-fixture-isolated neo4j:5.26-community");
assert.equal(execFileSync("docker",["network","inspect","--format","{{.Internal}}","eve-r3-fixture-isolated"],{encoding:"utf8"}).trim(),"true");
const patch = JSON.parse(readFileSync(new URL("./catalog-patch.json",import.meta.url),"utf8"));
function run(query) {
  return execFileSync("docker",["exec","-i",container,"cypher-shell","--non-interactive","--format","plain"],{
    input:query,encoding:"utf8",stdio:["pipe","pipe","pipe"],
  });
}
run(`MERGE (org:Organization {uid:'hu:fixture:org', name:'Fixture org'})
MERGE (offer:Offer {uid:'hu:fixture:offer', name:'Fixture offer'})
MERGE (assertion:Assertion {uid:'hu:fixture:assertion',predicate:'OFFER_PRICE_LIST',valueNumber:17.5,unitCode:'iso4217:USD'})
MERGE (assertion)-[:HAS_SUBJECT]->(offer)
MERGE (assertion)-[:ASSERTED_BY]->(org)
MERGE (offer)-[:SELLER_OF_RECORD {assertionUid:assertion.uid}]->(org)
MERGE (s:ChemicalSubstance {uid:'hu:fixture:substance'})
MERGE (status:LegalStatus {uid:'hu:fixture:status',statusKind:'fixture-status'})
MERGE (status)-[:STATUS_OF {assertionUid:assertion.uid}]->(s)
MERGE (loc:SourceLocator {uid:'hu:fixture:locator'})
MERGE (assertion)-[:HAS_EVIDENCE {origin:'DECLARED'}]->(loc);`);
const cases = [
  [patch.corrections[0],"hu:fixture:offer",["17.5","iso4217:USD"]],
  [patch.proposedTemplates[0],"hu:fixture:org",["SELLER_OF_RECORD","hu:fixture:locator"]],
  [patch.proposedTemplates[1],"hu:fixture:substance",["fixture-status","hu:fixture:locator"]],
];
for (const [template,uid,expected] of cases) {
  assert.equal("sha256:"+createHash("sha256").update(template.statement).digest("hex"),template.statementDigest);
  const params = `:param {uid: '${uid}', label: 'Offer'}\n`;
  run(params+"EXPLAIN "+template.statement+";\n");
  const rows = run(params+template.statement+";\n");
  for (const value of expected) assert.ok(rows.includes(value),template.id+" missing "+value);
  console.log(template.id+" EXPLAIN and fixture values passed");
}
