import assert from "node:assert/strict";
import { fileURLToPath } from "node:url";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

const entry = fileURLToPath(new URL("./trial-sources-mcp.mjs", import.meta.url));
const live = process.argv.includes("--live");
const requests = {
  pubmed_search: { query: "35998039[PMID]", size: 1 },
  pubmed_get: { pmids: ["35998039"] },
  trials_search: { query: "NCT03754842", size: 1 },
  trial_get: { nct: "NCT03754842" }
};
const check = {
  pubmed_search: value => value.pmids[0] === "35998039",
  pubmed_get: value => value.records[0].pmid === "35998039",
  trials_search: value => value.records[0].nct === "NCT03754842",
  trial_get: value => value.record.nct === "NCT03754842"
};

for (const [scope, expected] of Object.entries({
  all: Object.keys(requests), pubmed: ["pubmed_get", "pubmed_search"], clinicaltrials: ["trial_get", "trials_search"]
})) {
  const client = new Client({ name: "bks-sources-smoke", version: "0.1.0" });
  const transport = new StdioClientTransport({ command: process.execPath, args: [entry, scope] });
  try {
    await client.connect(transport);
    const { tools } = await client.listTools();
    assert.deepEqual(tools.map(tool => tool.name).sort(), [...expected].sort());
    for (const tool of tools) assert.equal(tool.annotations.readOnlyHint, true);
    if (scope !== "all") continue;
    const rejected = await client.callTool({ name: "trial_get", arguments: { nct: "bad" } });
    assert.equal(rejected.isError, true);
    const invalidField = await client.callTool({ name: "trials_search", arguments: { query: "test", field: "unknown" } });
    assert.equal(invalidField.isError, true);
    if (live) {
      for (const [name, args] of Object.entries(requests)) {
        const result = await client.callTool({ name, arguments: args }, undefined, { timeout: 90_000 });
        assert.ok(!result.isError, result.content[0].text);
        const value = JSON.parse(result.content[0].text);
        assert.match(value.source.sha256, /^[a-f0-9]{64}$/);
        assert.ok(check[name](value), name);
      }
      const intervention = await client.callTool({
        name: "trials_search", arguments: { query: "pterostilbene", field: "intervention", size: 1 }
      }, undefined, { timeout: 90_000 });
      assert.ok(!intervention.isError, intervention.content[0].text);
      const value = JSON.parse(intervention.content[0].text);
      assert.equal(new URL(value.source.url).searchParams.get("query.intr"), "pterostilbene");
      assert.equal(value.records.length, 1);
      assert.ok(value.count > 1 && value.nextToken);
      const continuation = await client.callTool({
        name: "trials_search",
        arguments: { query: "pterostilbene", field: "intervention", size: 1, token: value.nextToken }
      }, undefined, { timeout: 90_000 });
      assert.ok(!continuation.isError, continuation.content[0].text);
      const second = JSON.parse(continuation.content[0].text);
      assert.equal(second.records.length, 1);
      assert.notEqual(second.records[0].nct, value.records[0].nct);
      assert.ok(second.count === null || second.count === value.count);
      assert.equal(new URL(second.source.url).searchParams.get("pageToken"), value.nextToken);
    }
  } finally {
    await client.close();
  }
}
console.log(live ? "Scope, validation, four tools and both registry search fields passed." : "Scope and input validation passed.");
