import {writeFileSync} from "node:fs";
import {execFileSync} from "node:child_process";
import {performance} from "node:perf_hooks";
import {openWorkspace} from "../../../../packages/schema-workspace/dist/workspace.js";
import {consumerRoute,consumerStages} from "../../../../packages/schema-workspace/dist/consumer-route.js";
const ws=openWorkspace(), cases=[
  ["diagnostic","Which test, assay and report row supports the vendor attribution in the HbA1c block?"],
  ["supplement","Which patent example and label version establish the material in this softgel formulation?"]];
const runs=[];
for(const [feature,query] of cases) for(const stage of consumerStages){
  const start=performance.now(),r=await consumerRoute(ws,query,stage);
  if(r.unresolved.length || r.status!=="feature-match")throw Error("Scope drift");
  runs.push({feature,query,stage,elapsedMs:performance.now()-start,route:r});
}
const processCold=[];
for (const [feature,question] of cases) {
  const start=performance.now();
  const route=JSON.parse(execFileSync(process.execPath,["packages/schema-workspace/dist/cli.js","consumer-route",question,"--stage","preflight","--json"],{encoding:"utf8"}));
  processCold.push({feature,elapsedMs:performance.now()-start,status:route.status});
}
writeFileSync(new URL("stage-traces.json",import.meta.url),JSON.stringify({source:"Local BKS consumer-route, Codex harness",runs,processCold},null,2)+"\n");
