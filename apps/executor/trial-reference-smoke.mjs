import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { once } from "node:events";
import { createInterface } from "node:readline";
import { fileURLToPath } from "node:url";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

const entry = fileURLToPath(new URL("./trial-reference-preview.mjs", import.meta.url));
const http = spawn(process.execPath, [entry, "http", "0"], { stdio: ["ignore", "pipe", "inherit"], windowsHide: true });
const closed = once(http, "exit");
const lines = createInterface({ input: http.stdout });
const client = new Client({ name: "reference-preview-smoke", version: "1" });
try {
  const address = (await Promise.race([once(lines, "line"), closed]))[0];
  assert.match(address, /^http:\/\/127\.0\.0\.1:\d+$/);
  await client.connect(new StdioClientTransport({ command: process.execPath, args: [entry, "mcp"] }));
  assert.deepEqual((await client.listTools()).tools.map(tool => tool.name), ["trial_reference_open"]);
  for (const [report, ref, code, status] of [
    ["PMC9675477", "B23", 200, "found"], ["PMC9675477", "B99", 404, "entry_unavailable"],
    ["PMC5701244", "B1", 404, "report_unavailable"]
  ]) {
    const response = await fetch(`${address}/v1/trial-reports/${report}/references/${ref}`);
    assert.equal(response.status, code);
    const value = await response.json();
    const mcp = await client.callTool({ name: "trial_reference_open", arguments: { report, entry: ref } });
    assert.deepEqual(JSON.parse(mcp.content[0].text), value);
    assert.equal(value.status, status);
    if (status === "found") {
      assert.equal(value.reference.entry, ref);
      assert.ok(value.reference.occurrences.length > 0);
      assert.match(value.source.snapshotSha256, /^[a-f0-9]{64}$/);
    }
  }
  assert.equal((await fetch(`${address}/v1/trial-reports/invalid/references/B1`)).status, 400);
  console.log("HTTP and MCP agree on a reference with occurrences, an absent entry and an unavailable report.");
} finally {
  await client.close();
  lines.close();
  http.kill();
  await closed;
}
