#!/usr/bin/env node
// Assembles deploy/vercel-executor/: the BKS knowledge executor (apps/executor) as one Vercel Function.
// Owner decision 2026-11-23 (John): host the v2.3.0 executor on Vercel (the Fly app stays on hold).
//
//   node scripts/build-vercel-executor.mjs        then: cd deploy/vercel-executor && vercel deploy --prod
//
// The bundle sits at packages/schema-workspace/dist/executor.mjs inside the deploy directory, so every
// `../../..` repository-root resolution in schema-workspace (pinnedDir, defaultWorkspaceDir, release root)
// lands on the deploy root, where schema/pinned/ and workspace/ are copied. The module loader's directory
// scan is replaced by static imports of the same modules.
import { cpSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

// esbuild is not a BKS dependency: pass ESBUILD_MODULE=<path to esbuild/lib/main.js> (e.g. from the eve agent project).
const { buildSync } = await import(process.env.ESBUILD_MODULE ? pathToFileURL(process.env.ESBUILD_MODULE).href : "esbuild");

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const OUT = join(ROOT, "deploy/vercel-executor");
const MODULES = ["admission", "baseline", "capability", "dispatch", "read", "read-v1", "schema", "write"];

rmSync(OUT, { recursive: true, force: true });
mkdirSync(join(OUT, "packages/schema-workspace/dist"), { recursive: true });
mkdirSync(join(OUT, "api"), { recursive: true });
cpSync(join(ROOT, "schema/pinned"), join(OUT, "schema/pinned"), { recursive: true });
cpSync(join(ROOT, "workspace"), join(OUT, "workspace"), { recursive: true });

const entry = join(ROOT, "apps/executor/src/.vercel-entry.ts");
writeFileSync(
  entry,
  `import { assertBiotechDbPlane, assertTargetAllowed } from "@bks/kg-ops";
import { createApp } from "./app.ts";
import { createContext } from "./context.ts";
${MODULES.map((m, i) => `import { executorModule as m${i} } from "./modules/${m}.ts";`).join("\n")}

if (process.env.BKS_BIOTECH_GRAPH_URI) assertTargetAllowed(process.env.BKS_BIOTECH_GRAPH_URI, process.env);
assertBiotechDbPlane(process.env);
const ctx = createContext(process.env);
const app = createApp(ctx, [${MODULES.map((_, i) => `m${i}`).join(", ")}]);

// Vercel Web handler: the rewrite sends every path here; restore the original path for Hono's router.
async function handler(request: Request): Promise<Response> {
  const url = new URL(request.url);
  const original = request.headers.get("x-bks-path") ?? url.searchParams.get("__p");
  if (original) {
    url.pathname = original;
    url.searchParams.delete("__p");
    request = new Request(url, request);
  }
  return app.fetch(request);
}
export const GET = handler;
export const POST = handler;
`,
);
try {
  buildSync({
    entryPoints: [entry],
    bundle: true,
    platform: "node",
    format: "esm",
    target: "node22",
    outfile: join(OUT, "packages/schema-workspace/dist/executor.mjs"),
    banner: { js: "import{createRequire}from'module';const require=createRequire(import.meta.url);" },
    logLevel: "warning",
    absWorkingDir: join(ROOT, "apps/executor"),
  });
} finally {
  rmSync(entry, { force: true });
}

writeFileSync(join(OUT, "api/index.mjs"), `export { GET, POST } from "../packages/schema-workspace/dist/executor.mjs";\n`);
writeFileSync(join(OUT, "package.json"), JSON.stringify({ name: "bks-executor-vercel", private: true, type: "module", engines: { node: "24.x" } }, null, 2));
writeFileSync(
  join(OUT, "vercel.json"),
  JSON.stringify(
    {
      $schema: "https://openapi.vercel.sh/vercel.json",
      framework: null,
      buildCommand: "",
      outputDirectory: ".",
      functions: { "api/index.mjs": { includeFiles: "{schema/**,workspace/**,packages/**}", maxDuration: 120, memory: 1024 } },
      rewrites: [{ source: "/:path*", destination: "/api/index.mjs?__p=/:path*" }],
    },
    null,
    2,
  ),
);
writeFileSync(join(OUT, ".vercelignore"), "node_modules\n.env*\n");
console.log(JSON.stringify({ ok: true, out: OUT }));
