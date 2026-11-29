// One paid request per invocation. Run from BKS with Node 24 and the selected provider's key.
import { readFile } from "node:fs/promises";
import { createHash } from "node:crypto";

const fixtureBytes = await readFile(new URL("./decision-probe.json", import.meta.url));
const { state, questions } = JSON.parse(fixtureBytes);
const stage = process.argv[2];
const booleanFields = Object.fromEntries(questions.map(({ id }) => [id, { type: "boolean" }]));
const openaiQuestions = questions.map(({ id, text }) => ({ type: "predicate", name: id, instructions: text }));
const jevQuestions = Object.fromEntries(questions.map(({ id, text }) => [id, { type: "noul", instructions: text }]));
const routes = {
  jev: {
    url: "https://api.typesafe.ai/v1/systemone", key: "JEV_API_KEY",
    body: { model: "jev-1.13.0", state, questions: jevQuestions },
    scores: data => Object.fromEntries(Object.entries(data.answers).map(([id, a]) => [id, a.probability ?? a.noul])),
  },
  decisions: {
    url: "https://api.openai.com/v1/decisions", key: "OPENAI_API_KEY",
    body: { model: "gpt-6-luna", input: state, questions: openaiQuestions },
    scores: data => Object.fromEntries(data.answers.map(a => [a.name, a.probability])),
  },
  conventional: {
    url: "https://api.openai.com/v1/responses", key: "OPENAI_API_KEY",
    body: { model: "gpt-6.2-sol", input: JSON.stringify({ state, questions: openaiQuestions }),
      instructions: "Answer each question using only the supplied evidence.", reasoning: { effort: "low" },
      max_output_tokens: 500, store: false, text: { format: { type: "json_schema", name: "evidence",
        strict: true, schema: { type: "object", additionalProperties: false,
          required: Object.keys(booleanFields), properties: booleanFields } } } },
    scores: data => JSON.parse(data.output.flatMap(o => o.content ?? []).find(c => c.type === "output_text").text),
  },
};
if (!Object.hasOwn(routes, stage)) throw Error("Select jev, decisions or conventional.");
const route = routes[stage];
if (!process.env[route.key]) throw Error("Missing " + route.key);
const start = performance.now();
const response = await fetch(route.url, { method: "POST", redirect: "error",
  headers: { authorization: "Bearer " + process.env[route.key], "content-type": "application/json" },
  body: JSON.stringify(route.body), signal: AbortSignal.timeout(60000) });
const data = await response.json();
const result = { fixtureSha256: createHash("sha256").update(fixtureBytes).digest("hex"), providerArm: stage,
  model: data.model ?? route.body.model, status: response.status, latencyMs: Math.round(performance.now() - start) };
if (response.ok) {
  const scores = route.scores(data);
  result.cases = questions.map(({ id, gold }) => {
    const value = scores[id];
    if (stage === "conventional" ? typeof value !== "boolean" : !Number.isFinite(value) || value < 0 || value > 1)
      throw Error("Unexpected response for " + id);
    const selected = stage === "conventional" ? value : value >= 0.5;
    return { id, gold, value, selected, correct: gold === selected };
  });
  result.usage = data.usage ?? null;
} else {
  result.error = data.error?.code ?? data.error?.type ?? ("HTTP_" + response.status);
  process.exitCode = 1;
}
console.log(JSON.stringify(result, null, 2));
