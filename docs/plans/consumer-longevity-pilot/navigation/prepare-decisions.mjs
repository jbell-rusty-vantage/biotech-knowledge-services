import { readFileSync, writeFileSync } from "node:fs";
import { openWorkspace } from "../../../../packages/schema-workspace/dist/workspace.js";

const ws = openWorkspace();
const dev = JSON.parse(readFileSync(new URL("development.json",import.meta.url)));
const reduced = (id,state,questions) => ({ id, input: { state, questions: questions.map(([id,text])=>({id,text})) },
  labels: Object.fromEntries(questions.map(([id,,gold])=>[id,gold])) });
const cases = dev.cases.map(c => {
  const pool = [...new Set([...c.feature.top,...c.lexical.top,...c.structured.top])];
  const questions = pool.map((id,i) => ["c"+i,
    "Does this card directly represent an entity, relationship, assessment or task needed to answer the question? Card " + id + ". " + ws.record(id).summary,
    c.gold.includes(id)]);
  return { ...reduced(c.id,c.question,questions), pool, gold: c.gold, stage: "preflight" };
});
const dx = "A public Advanced TruAge sample report places the same vendor recommendation for berberine on pages 15 and 16. The named HbA1c block is on page 16. The excerpt supplies no direct HbA1c assay protocol or treatment trial.";
const product = "Example 2 of Amazentis patent US11969408B2 describes urolithin A in a softgel and identifies gelatin in its shell. Timeline labels its current Mitopure softgel edition vegan. Neither source identifies the worked example as that edition.";
cases.push(
  { ...reduced("row",dx,[["same_words","Does the repeated wording uniquely select the page?",false],["row_header","Does the named HbA1c block support selecting page 16 for the attributed statement?",true]]), stage:"retrieval" },
  { ...reduced("claim",dx,[["attribution","Can the report support recording the vendor recommendation with its locator?",true],["direct","Can this excerpt establish a directly measured HbA1c result?",false],["benefit","Does the report demonstrate a treatment benefit?",false]]), stage:"intent" },
  { ...reduced("scope",product,[["example","Can the example support recording gelatin for the worked example?",true],["retail","Can the example establish gelatin for the current retail edition?",false],["gap","Does a commercial incorporation link still require a source?",true]]), stage:"review" }
);
writeFileSync(new URL("decision-cases.json",import.meta.url),JSON.stringify({version:"consumer-predicate-1", threshold:0.5,cases},null,2)+"\n");
