// Resolve only the 10 locator IDs already returned by the fixed acceptance reads.
import {readFileSync,writeFileSync} from "node:fs";
import {GraphClient,toJson} from "../../../../packages/kg-ops/dist/index.js";
const dir=".scratch/consumer-longevity-pilot";
const answers=JSON.parse(readFileSync(dir+"/readback.json","utf8"));
if (answers.length!==10 || !answers.every(a=>a.rows.length===1)) throw Error("ten completed acceptance reads required");
const client=new GraphClient({uri:"bolt://127.0.0.1:17687",database:"neo4j",username:"neo4j",
  password:readFileSync(dir+"/local-graph.password","utf8").trim()});
const request=answers.map(a=>({id:a.id,uid:a.rows[0].locator}));
try {
  const rows=await client.read(async tx=>(await tx.run(`UNWIND $request AS item
    MATCH (l:SourceLocator {uid:item.uid})<-[:HAS_LOCATOR]-(s:SourceSnapshot)<-[:HAS_SNAPSHOT]-(src:Source)
    RETURN item.id AS id,l.uid AS locator,l.exact AS exact,l.page AS page,l.section AS section,
           l.selectorKind AS selectorKind,src.canonicalUri AS url,s.contentHash AS sourceHash
    ORDER BY id LIMIT 11`,{request})).records.map(r=>toJson(r.toObject())));
  if (rows.length!==10 || new Set(rows.map(r=>r.id)).size!==10) throw Error("unresolved or duplicate locator");
  writeFileSync(dir+"/score-locators.json",JSON.stringify(rows,null,2));
  console.log(rows.map(r=>[r.id,r.selectorKind,r.page,r.exact?.length]));
} finally {await client.close();}
