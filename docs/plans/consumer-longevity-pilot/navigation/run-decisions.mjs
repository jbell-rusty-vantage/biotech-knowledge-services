// Calls the KS CLI in a separate process. Input files contain only state and questions.
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
const arm = process.argv[2], count = Number(process.argv[3] ?? 19);
const rates = { jev: [0.042,0], "openai-decisions": [0.1,0], "openai-responses": [2,10] };
if (!Object.hasOwn(rates,arm) || !Number.isInteger(count) || count < 1 || count > 19) throw Error("Expected arm and optional 1-19 case limit");
const fixture = readFileSync(new URL("decision-cases.json",import.meta.url));
const digest = input => createHash("sha256").update(input).digest("hex");
const fixtureSha256 = digest(fixture);
const { cases,threshold } = JSON.parse(fixture);
const ks = fileURLToPath(new URL("../../../../../../platform/agent-knowledge-services/",import.meta.url));
const scratch = resolve(".scratch/consumer-longevity-pilot/decisions");
mkdirSync(scratch,{recursive:true});
const output = new URL("results-"+arm+".json",import.meta.url);
const report = existsSync(output) ? JSON.parse(readFileSync(output)) : { arm,fixtureSha256,threshold,estimates:rates[arm], results:[] };
if (report.fixtureSha256 !== fixtureSha256) throw Error("Existing report has a different fixture");
// Per-arm reservations stay inside the owner's $3 shared OpenAI / $1 Jev allocation.
const budget = {jev: 1, "openai-decisions": 0.5, "openai-responses": 2.5}[arm];
const reserve = {jev: 0.015, "openai-decisions": 0.025, "openai-responses": 0.07}[arm];
for (const c of cases.slice(0,count)) {
  if (report.results.some(r=>r.id===c.id && !r.error)) continue;
  const spend = report.results.reduce((s,r)=>s+(r.estimatedUSD ?? reserve),0);
  if (spend + reserve > budget) throw Error("Arm reservation exhausted");
  const input = join(scratch,arm+"-"+c.id+".json");
  writeFileSync(input,JSON.stringify(c.input));
  const result = spawnSync(process.execPath,["--env-file=.env","apps/jev/dist/index.js","decide",arm,input], {
    cwd:ks, encoding:"utf8",windowsHide:true,timeout:80000, env:{...process.env,JEV_DATABASE_PATH:join(scratch,"jev.sqlite")} });
  const inputDigest = digest(JSON.stringify(c.input));
  let row;
  if (result.status !== 0) {
    const error = result.stderr?.match(/\{"error":"([^"\n]+)"\}/)?.[1] ?? result.error?.code ?? "CLI exit "+result.status;
    row = {id:c.id,stage:c.stage,inputDigest,error};
  } else {
    const r = JSON.parse(result.stdout);
    if (r.inputDigest !== inputDigest) throw Error("Input digest mismatch");
    const rank = c.input.questions.map(q=>q.id).sort((a,b)=>Number(r.values[b])-Number(r.values[a]));
    const top = c.pool ? rank.slice(0,10).map(key=>c.pool[Number(key.slice(1))]) : undefined;
    const decisions = Object.entries(c.labels).map(([id,gold])=>({id,gold,value:r.values[id],correct:(Number(r.values[id])>=threshold)===gold}));
    const estimatedUSD = (r.usage.inputTokens*rates[arm][0] + r.usage.outputTokens*rates[arm][1])/1e6;
    row = {id:c.id, stage:c.stage,...r, decisions, ...(top ? {top,recall:top.filter(id=>c.gold.includes(id)).length/c.gold.length} : {}),estimatedUSD};
  }
  report.results.push(row);
  writeFileSync(output,JSON.stringify(report,null,2)+"\n");
  console.log(c.id,row.error ?? row.estimatedUSD);
  if (row.error) { process.exitCode=1; break; }
}
