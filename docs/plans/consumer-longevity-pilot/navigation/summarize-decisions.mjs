import { readFileSync,writeFileSync } from "node:fs";
const files=["jev","openai-decisions","openai-responses"];
const reports=files.map(arm=>JSON.parse(readFileSync(new URL("results-"+arm+".json",import.meta.url))));
const median=xs=>{const s=xs.toSorted((a,b)=>a-b);return (s[Math.floor((s.length-1)/2)]+s[Math.ceil((s.length-1)/2)])/2;};
if(reports.some(r=>r.fixtureSha256!==reports[0].fixtureSha256||r.results.length!==19||r.results.some(x=>x.error)))throw Error("Incomplete paired fixture");
for(let i=0;i<19;i++)if(new Set(reports.map(r=>r.results[i].inputDigest)).size!==1)throw Error("Provider input mismatch");
const arms=reports.map(report=>{
  const xs=report.results, nav=xs.filter(x=>x.stage==="preflight"),down=xs.filter(x=>x.stage!=="preflight");
  const predicates=xs.flatMap(x=>x.decisions),correct=predicates.filter(p=>p.correct).length,
    estimatedUSD=xs.reduce((s,x)=>s+x.estimatedUSD,0);
  return {arm:report.arm,calls:xs.length,inputTokens:xs.reduce((s,x)=>s+x.usage.inputTokens,0),outputTokens:xs.reduce((s,x)=>s+x.usage.outputTokens,0),
    estimatedUSD,estimatedUSDPerCorrectPredicate:estimatedUSD/correct,macroRecallAt10:nav.reduce((s,x)=>s+x.recall,0)/nav.length,
    routingCases:nav.length,predicates:predicates.length,correct,downstreamCorrect:down.flatMap(x=>x.decisions).filter(p=>p.correct).length,
    downstreamPredicates:down.flatMap(x=>x.decisions).length,falsePositives:predicates.filter(p=>!p.correct&&!p.gold).length,
    falseNegatives:predicates.filter(p=>!p.correct&&p.gold).length,firstRequestMs:xs[0].latencyMs,medianSubsequentRequestMs:median(xs.slice(1).map(x=>x.latencyMs)),
    wrongDownstream:down.flatMap(x=>x.decisions.filter(p=>!p.correct).map(p=>x.id+"."+p.id))};
});
const summary={fixtureSha256:reports[0].fixtureSha256,samePayloadAllArms:true,
  selection:"Independent predicates at 0.5. For recall, rank the fixed union of lexical, structured and feature candidates by score with stable feature-order ties. Sol supplies booleans.",
  arms,frontierEscalations:0,verifiedEffectsAttributedToDecisionArms:0,billedUSD:null};
writeFileSync(new URL("decision-summary.json",import.meta.url),JSON.stringify(summary,null,2)+"\n");console.log(arms);
