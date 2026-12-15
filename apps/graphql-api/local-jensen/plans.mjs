import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {parse} from "graphql";
import neo4j from "neo4j-driver";

const roots = parse(readFileSync(new URL("roots.graphql",import.meta.url),"utf8")).definitions[0].fields;
const pin = JSON.parse(readFileSync(new URL("../../../schema/pinned/PIN.json",import.meta.url)));
const auth = readFileSync(new URL("../../../.scratch/canonical-jensen/neo4j-auth.txt",import.meta.url),"utf8").trim();
assert.match(auth,/^neo4j\/[a-f0-9]{48}$/i);
const driver = neo4j.driver("bolt://127.0.0.1:7693", neo4j.auth.basic("neo4j", auth.slice(6)),
  {maxConnectionPoolSize:1,telemetryDisabled:true});
const session = driver.session({database:"neo4j",defaultAccessMode:neo4j.session.READ});
const plans = [];
try {
  const markers = await session.run("MATCH (m:KsReleaseMarker) WITH max(m.installedAt) AS latest MATCH (m:KsReleaseMarker {installedAt: latest}) RETURN m");
  assert.equal(markers.records.length,1);
  const marker=markers.records[0].get("m").properties;
  assert.equal(marker.migrationRunId,"canonical-jensen-local");
  assert.equal(marker.schemaReleaseDigest,pin.schemaReleaseDigest);
  assert.equal(marker.releaseId,pin.releaseId);
  assert.equal(marker.ddlDigest,pin.ddlDigest);
  for (const root of roots) {
    const statement = root.directives.find(d=>d.name.value==="cypher").arguments.find(a=>a.name.value==="statement").value.value;
    const {summary} = await session.run("EXPLAIN "+statement);
    assert.equal(summary.queryType,"r");
    function flatten(plan) {
      return [{operator:plan.operatorType,details:plan.arguments.Details ?? ""}, ...plan.children.flatMap(flatten)];
    }
    const operators = flatten(summary.plan);
    plans.push({field:root.name.value,queryType:summary.queryType,indexes:operators.filter(op=>op.operator.includes("Index")),
      scans:operators.filter(op=>op.operator.includes("Scan")),operators:operators.map(op=>op.operator)});
  }
} finally { await session.close(); await driver.close(); }
console.log(JSON.stringify({release:pin.releaseId, scope:"EXPLAIN of the three static @cypher bodies",plans},null,2));
