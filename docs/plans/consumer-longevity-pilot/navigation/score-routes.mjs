// From BKS: node docs/plans/consumer-longevity-pilot/navigation/score-routes.mjs <cases.jsonl> <report.json>
import { readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { openWorkspace } from "../../../../packages/schema-workspace/dist/workspace.js";
import { consumerRoute } from "../../../../packages/schema-workspace/dist/consumer-route.js";
import { evalSearch, loadEvalTasks, median, pairedBootstrapCI } from "../../../../packages/schema-workspace/dist/eval.js";

const [input, out] = process.argv.slice(2);
if (!input || !out) throw Error("Expected labelled cases JSONL and output path");
const ws = openWorkspace();
const { tasks } = loadEvalTasks(input);
const lexical = await evalSearch(ws, { tasks, mode: "lexical", k: 10, measure: true });
const structured = await evalSearch(ws, { tasks, mode: "structured", k: 10, measure: true });
const cases = [];
for (const [i, task] of tasks.entries()) {
  const t = performance.now();
  const route = await consumerRoute(ws, task.prompt, "preflight");
  const elapsedMs = performance.now() - t;
  const top = route.candidates.map(c => c.id);
  const found = top.filter(id => task.gold.includes(id));
  let discoveryBytes = 0;
  for (const card of route.candidates) {
    discoveryBytes += Buffer.byteLength([card.id, card.path, card.summary].join(" "));
    if (task.gold.includes(card.id)) break;
  }
  cases.push({ id: task.id, question: task.prompt, gold: task.gold, lexical: lexical.perTask[i], structured: structured.perTask[i],
    feature: { routes: route.routes, top, found, unresolved: route.unresolved,
      recall: task.gold.length ? found.length / task.gold.length : null,
      elapsedMs, discoveryTokens: Math.ceil(discoveryBytes / 4), bytes: Buffer.byteLength(JSON.stringify(route)) } });
}
const scored = cases.filter(c => c.gold.length);
if (!scored.length) throw Error("No gold card lists on input cases");
const recall = scored.map(c => c.feature.recall);
const stats = { scored: scored.length, lexicalRecallAt10: lexical.recallAt10, structuredRecallAt10: structured.recallAt10,
  featureRecallAt10: recall.reduce((a,b)=>a+b,0)/scored.length,
  featureTargetHits: scored.reduce((s,c)=>s+c.feature.found.length,0), targetCards: scored.reduce((s,c)=>s+c.gold.length,0),
  anyTarget: scored.filter(c=>c.feature.found.length).length,
  pairedDelta95: pairedBootstrapCI(scored.map(c=>c.lexical.recallAt10),recall), medianDiscoveryTokens: median(scored.map(c=>c.feature.discoveryTokens)),
  medianWarmMs: median(scored.map(c=>c.feature.elapsedMs)), medianContextBytes: median(scored.map(c=>c.feature.bytes)) };
const hash = b => createHash("sha256").update(b).digest("hex");
writeFileSync(out, JSON.stringify({ format: "bks-route-comparison.v1", fixtureSha256: hash(readFileSync(input)),
  routerSha256: hash(readFileSync(new URL("../../../../packages/schema-workspace/src/consumer-route.ts", import.meta.url))),
  release: lexical.release, stats, cases },null,2)+"\n");
console.log(JSON.stringify(stats));
