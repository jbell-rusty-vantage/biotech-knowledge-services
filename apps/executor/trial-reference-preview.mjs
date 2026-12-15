import { createServer } from "node:http";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { openTrialReference } from "./trial-reference-reader.mjs";

const input = { report: z.string().regex(/^PMC[1-9][0-9]{0,9}$/), entry: z.string().regex(/^B[1-9][0-9]{0,3}$/) };
const schema = z.object(input);
const mode = process.argv[2];
if (mode === "mcp") {
  const server = new McpServer({ name: "bks-trial-reference-preview", version: "0.1.0" });
  server.registerTool("trial_reference_open", {
    description: "Open a report's numbered bibliography entry and in-text source locations in a local design fixture.",
    inputSchema: input,
    annotations: { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false }
  }, async ({ report, entry }) => {
    const value = await openTrialReference(report, entry);
    return { content: [{ type: "text", text: JSON.stringify(value) }] };
  });
  await server.connect(new StdioServerTransport());
} else if (mode === "http") {
  const port = Number(process.argv[3] ?? 7492);
  if (!Number.isInteger(port) || port < 0 || port > 65535) throw new Error("Invalid HTTP port");
  const server = createServer(async (request, response) => {
    response.setHeader("Content-Type", "application/json");
    const path = /^\/v1\/trial-reports\/([^/?]+)\/references\/([^/?]+)$/.exec(request.url);
    if (request.method !== "GET" || !path) {
      response.writeHead(404).end(JSON.stringify({ status: "route_unavailable" }));
      return;
    }
    const args = schema.safeParse({ report: path[1], entry: path[2] });
    if (!args.success) {
      response.writeHead(400).end(JSON.stringify({ status: "invalid_identifier" }));
      return;
    }
    try {
      const value = await openTrialReference(args.data.report, args.data.entry);
      response.writeHead(value.status === "found" ? 200 : 404).end(JSON.stringify(value));
    } catch {
      response.writeHead(503).end(JSON.stringify({ status: "fixture_unavailable" }));
    }
  });
  server.listen(port, "127.0.0.1", () => console.log(`http://127.0.0.1:${server.address().port}`));
} else {
  throw new Error("Select http [port] or mcp");
}
