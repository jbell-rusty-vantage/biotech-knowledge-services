import { execFile } from "node:child_process";
import { setTimeout as delay } from "node:timers/promises";
import { fileURLToPath } from "node:url";
import { promisify } from "node:util";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const run = promisify(execFile);
const script = fileURLToPath(new URL("../../scripts/trial_sources.py", import.meta.url));
const python = process.platform === "win32" ? "python" : "python3";
const provider = process.argv[2] ?? "all";
if (process.argv.length > 3 || !["all", "pubmed", "clinicaltrials"].includes(provider)) {
  throw new Error("Choose one scope: all, pubmed, or clinicaltrials");
}

const server = new McpServer({ name: "bks-trial-sources-" + provider, version: "0.1.0" });
const query = z.string().trim().min(1).max(3000);
const size = z.number().int().min(1).max(100).default(20);
const annotations = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: true };
let busy = false;
let lastRequest = 0;

async function callProvider(prefix, value, options, signal) {
  if (busy) return { isError: true, content: [{ type: "text", text: "Provider process is busy. Retry this read after the current call finishes." }] };
  busy = true;
  try {
    const remaining = lastRequest + 350 - Date.now();
    if (remaining > 0) await delay(remaining, undefined, { signal });
    lastRequest = Date.now();
    const { stdout } = await run(python, [script, ...options, prefix, "--", value], {
      timeout: 75_000, maxBuffer: 16 * 1024 * 1024, windowsHide: true, signal, encoding: "utf8"
    });
    JSON.parse(stdout);
    return { content: [{ type: "text", text: stdout.trim() }] };
  } catch (error) {
    const message = error.stderr?.trim() || error.code || "Invalid provider response";
    return { isError: true, content: [{ type: "text", text: "Provider read failed: " + String(message).slice(0, 600) }] };
  } finally {
    busy = false;
  }
}

if (provider !== "clinicaltrials") {
  server.registerTool("pubmed_search", {
    description: "Search PubMed with an Entrez query. Return PMIDs, count, query translation, warnings, next offset and source provenance.",
    inputSchema: { query, size, offset: z.number().int().min(0).max(9999).default(0) }, annotations
  }, ({ query, size, offset }, context) =>
    callProvider("pubmed-search", query, ["--size", String(size), "--offset", String(offset)], context.signal));

  server.registerTool("pubmed_get", {
    description: "Fetch PubMed article metadata and abstracts for 1 to 40 distinct PMIDs, preserving missing IDs and correction links.",
    inputSchema: { pmids: z.array(z.string().regex(/^[1-9][0-9]{0,8}$/)).min(1).max(40)
      .refine(ids => new Set(ids).size === ids.length, "PMIDs must be distinct") }, annotations
  }, ({ pmids }, context) => callProvider("pubmed-get", pmids.join(","), [], context.signal));
}

if (provider !== "pubmed") {
  server.registerTool("trials_search", {
    description: "Search ClinicalTrials.gov v2 using the term or intervention field. Return NCT IDs and titles, total count when supplied (otherwise null), next page token and source provenance.",
    inputSchema: { query, size, field: z.enum(["term", "intervention"]).default("term"),
      token: z.string().min(1).max(4096).optional() }, annotations
  }, ({ query, size, token, field }, context) =>
    callProvider("trials-search", query, ["--field", field, "--size", String(size), ...(token ? ["--token=" + token] : [])], context.signal));

  server.registerTool("trial_get", {
    description: "Fetch a ClinicalTrials.gov record by NCT ID with design, status, enrollment, arms, interventions, registered outcomes and reference roles.",
    inputSchema: { nct: z.string().regex(/^NCT[0-9]{8}$/) }, annotations
  }, ({ nct }, context) => callProvider("trial-get", nct, [], context.signal));
}

await server.connect(new StdioServerTransport());
