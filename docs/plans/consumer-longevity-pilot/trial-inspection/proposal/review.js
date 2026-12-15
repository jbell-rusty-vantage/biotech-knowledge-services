"use strict";
const $ = id => document.getElementById(id);
const esc = value => String(value).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const panels = {
 A: ["MRI and T2 signal", "The paired thigh images identify the injured region. The adjacent plot compares the change in T2 signal between groups at day 8.", "Split the representative scan pair from the group plot. The caption assigns 14 participants to NRPT and 12 to placebo for MRI. The authors report no detected group difference.", "Keep the image as published. Raw DICOM, calibrated intensity, scan-level participant identity and a reusable segmentation mask have not been established."],
 B: ["Creatine kinase", "A plasma marker of injury is plotted against time after injury. The figure label and caption differ in their spelling of the analyte.", "Retain both strings and the Methods locator. Link the injury-marker series to the sampled groups, baseline, plotted unit and symbol definition.", "A post-injury increase can document injury. It cannot establish faster recovery of strength."],
 C: ["Myoglobin", "The plasma myoglobin time series helps establish when muscle injury became detectable.", "Record the plasma compartment, time since injury and the data scale from the plot. Keep the 2-hour point distinct from 2 days.", "Arm-by-visit concentrations need source data or calibrated digitization. Qualitative change and exact concentration require different evidence."],
 D: ["Strength recovery", "The four plots show maximum voluntary contraction (MVC) and rate of force development (RFD), each at knee angles of 50° and 70°. Follow one plot across visits before comparing the treatment groups.", "The y-axis shows percentage change from time 0. The Methods place the day-0 strength measurement immediately after injury. The caption defines the asterisk relative to Pre. Preserve those baseline labels separately. The caption gives arithmetic mean ± SD, 16 NRPT and 15 placebo.", "The authors report decreased MVC and RFD after injury and no detected supplementation effect. They provide no numerical time-to-recovery contrast here. Leave “days faster” and the between-arm interval open."],
 E: ["Muscle soreness", "Three summaries show accumulated soreness with palpation, concentric contraction and eccentric contraction.", "Capture each assessment separately, with its area-under-the-curve scale and arm labels. Preserve the reported statistical test and time window when established.", "The authors describe a tendency toward lower soreness that did not reach significance. Soreness is a symptom outcome and has a different scope from dynamometer strength."]
};
function showPanel(key) {
 const [name, meaning, capture, limit] = panels[key];
 for (const button of $("panels").children) button.setAttribute("aria-pressed", String(button.textContent === key));
 $("panel-reading").innerHTML = '<h3>Panel '+key+' · '+name+'</h3><p>'+meaning+'</p><p><b>Capture</b> '+capture+'</p><p class="note">'+limit+'</p>';
}
for (const key of Object.keys(panels)) {
 const b = document.createElement("button"); b.textContent=key; b.setAttribute("aria-label","Panel "+key+", "+panels[key][0]); b.onclick=()=>showPanel(key); $("panels").append(b);
}
showPanel("D");
for (const name of Object.keys(evidence.cards)) $("type-select").add(new Option(name,name));
function showType() {
 const name=$("type-select").value;
 $("type-fields").textContent=evidence.cards[name].map(([field,type])=>field+"  "+type).join("\n");
 $("type-source").href="https://github.com/jbell-rusty-vantage/biotech-knowledge-services/blob/87e2c3c58d1b5a8832fabc347bc764d68a47fbee/workspace/sdl/"+name+".graphql";
}
$("type-select").value="StudyResult"; $("type-select").onchange=showType; showType();

for(const item of [...new Set(evidence.references.map(r=>r.route))].sort()) $("ref-route").add(new Option(item,item));
let allShown=false;
function showReferences(){
 const text=$("ref-query").value.trim().toLowerCase(), route=$("ref-route").value;
 const found=evidence.references.filter(r=>(route==="All routes"||r.route===route)&&
  (!text || String(r.n)===text || [r.title,r.author,r.pmid,r.doi,r.route,r.note].join(" ").toLowerCase().includes(text)));
 const rows=allShown?found:found.slice(0,6);
 $("ref-count").textContent=rows.length+" shown · "+found.length+" matching · 43 total";
 $("ref-list").innerHTML=rows.map(r=>{
  const passages=[...new Set(r.mentions.map(m=>m.section+" ¶"+m.p+(m.basis==="printed-range"?" (printed range)":"")))];
  return '<div class="refrow"><span class="tag">'+esc(r.route)+'</span><br><a href="https://pubmed.ncbi.nlm.nih.gov/'+r.pmid+'/">'+r.n+'. '+esc(r.title)+'</a><p>'+esc(r.note)+'</p><details><summary>Citation and indexing</summary><p>'+esc(r.author)+' · PMID '+r.pmid+' · '+esc(r.types.join(", "))+'</p><p>Jensen body paragraphs in deposited XML: '+esc(passages.join(", "))+'</p><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/#B'+r.n+'">As cited by Jensen</a>'+r.corrections.map(id=>' · <a href="https://pubmed.ncbi.nlm.nih.gov/'+id+'/">Original report '+id+'</a>').join("")+'</details></div>';
 }).join("");
 if (found.length>6) {const b=document.createElement("button");b.textContent=allShown?"Show fewer":"Show all "+found.length;b.onclick=()=>{allShown=!allShown;showReferences()};$("ref-list").append(b);}
}
$("ref-query").oninput=$("ref-route").onchange=()=>{allShown=false;showReferences()}; showReferences();

const f4="https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/#F4", s3="https://static-content.springer.com/esm/art%3A10.1038%2Fs41514-017-0016-9/MediaObjects/41514_2017_16_MOESM3_ESM.docx";
const cases=[
 ["strength","Outcome · Did strength return faster?","Jensen found no detectable advantage for NRPT on the measured strength trajectory.","Resolve strength → MVC / RFD → human injury trial → StudyResult → source locator. Match knee angle, time origin and placebo group.","Panel D measures the outcome. Panels A–C establish injury; panel E measures symptoms. A duration in days would require a prespecified recovery threshold or an appropriate time-to-event estimate.","Jensen · 32 randomized · 2 arms · 1 table, 6 figures, data supplement and disclosure forms.","Figure 4D",f4],
 ["product","Product · Does Basis support muscle recovery?","The tested combination raised blood NAD+ in Dellinger. Jensen studied a higher dose in muscle injury and detected no functional advantage.","Product → variant → package → label → ingredient material → compound. Reverse the administered-material path to trial arms, then assess exposure and outcome match.","Dellinger 1× used 250 mg NR + 50 mg PT daily. Jensen used 1,000 mg + 200 mg. Keep the comparison scoped to each trial’s material, dose and population. Retail-lot equivalence remains open.","Two trial families · primary biomarker source and injury study · inspect product edition separately.","Jensen strength series",f4],
 ["compound","Compound · Which ingredient drove the effect?","The component-specific contribution remains unidentified in the combination-versus-placebo comparison.","Chemical substance → ingredient material → intervention component → arm → comparator → result. Require a component-separating arm or factorial contrast.","NR-only studies are contextual candidates. A trial in a different population does not isolate the NR contribution to Jensen’s combination.","Jensen · two assigned regimens · publication Methods and registry exposure fields.","Registry arms","https://clinicaltrials.gov/study/NCT03754842"],
 ["exact","Exact number · What does the 40% refer to?","Dellinger’s approximate 40% was a lower-dose within-arm increase from baseline at day 30.","Exact trial and visit → S3 → change row × low dose and placebo → parent report.","Mean changes were +9.8 and −0.9 µg/mL, respectively. Their unadjusted difference is +10.7 µg/mL. Preserve the disagreement between the table heading and the cell denominators.","Dellinger · 120 randomized · 3 arms · 2 figures, 4 main tables, 7 supplementary tables and a correction.","Supplementary Table 3",s3],
 ["company","Company · What was Elysium’s role?","The Jensen report identifies Elysium as the supplier of active and matching placebo pills. Dellinger reports Elysium funded its study.","Organization ← HAS_STUDY_ROLE ← Study, with role, asserter, version and disclosure locator; retrieve the applicable report or correction.","Funding, supply, authorship and conduct are separate facts. The company’s role does not establish efficacy.","Jensen acknowledgments and competing interests · Dellinger Methods, disclosures and corrected supply statement.","Dellinger correction","https://www.nature.com/articles/s41514-018-0027-1"],
 ["citation","Citation · Why was an ibuprofen trial cited?","Jensen used reference 43 to inform the power calculation for its muscle stem-cell endpoint.","Methods citation → reference 43 → original report → population, injury model and assay → applicability assessment.","The comparator helps audit the design assumptions. That study supplies no NRPT treatment contrast.","Jensen statistics section · reference 43 · one separate controlled human study.","Mackey et al.","https://pubmed.ncbi.nlm.nih.gov/26936358/"],
 ["dataset","Dataset · Can the companion data estimate recovery?","The 2025 companion reuses material from the placebo arm. Its spatial data can inform tissue biology.","Dataset → source report → sampled subgroup → trial family → intervention assignment.","Retain the DREAMapp data, reanalyzed external accessions and request-only records separately. A placebo subset cannot supply a randomized treatment comparison.","Companion report · shared participants · Methods and Data availability.","Companion report","https://pmc.ncbi.nlm.nih.gov/articles/PMC12141666/"],
 ["panel","Image · What does the highlighted muscle show?","The authors identify increased T2 signal in the injured vastus lateralis at day 8.","Panel A → original image and caption → group T2 plot → linked Methods. Offer panel D only when strength is requested.","The paired images illustrate location. Quantifying group differences needs the plotted group analysis or underlying measurements.","Jensen Figure 4 · A contains MRI and separate group data · D contains the functional series.","Figure 4A",f4]
];
for(const c of cases) $("query-select").add(new Option(c[1],c[0]));
function showQuery(){
 const [,label,answer,path,limit,parent,source,url]=cases.find(c=>c[0]===$("query-select").value);
 $("query-result").innerHTML='<p class="tag">'+esc(label)+'</p><h3>'+esc(answer)+'</h3><p class="path">'+esc(path)+'</p><p>'+esc(limit)+'</p><p class="meta">'+esc(parent)+'</p><a href="'+url+'">'+esc(source)+'</a>';
}
$("query-select").onchange=showQuery;showQuery();
const storageKey="bks.nrpt.review.feedback.v1";
let feedback=[];
try {const stored=JSON.parse(localStorage.getItem(storageKey)||"[]");if(Array.isArray(stored))feedback=stored;}catch{}
function status(msg){$("feedback-status").textContent=msg+" "+feedback.length+" judgment(s) available to export.";}
status("Feedback stays in this browser.");
$("save-feedback").onclick=()=>{
 const item={example:$("query-select").value,revision:"2026-12-02.1",schemaPin:evidence.pin,sourceHashes:evidence.sourceHashes,judgment:$("judgment").value,note:$("comment").value.trim(),time:new Date().toISOString()};
 feedback.push(item);$("comment").value="";
 try{localStorage.setItem(storageKey,JSON.stringify(feedback));status("Saved in this browser.");}catch{status("Saved for this session. Export to retain it.");}
};
$("export-feedback").onclick=()=>{
 const a=document.createElement("a");const url=URL.createObjectURL(new Blob([JSON.stringify(feedback,null,2)],{type:"application/json"}));
 a.href=url;a.download="nrpt-review-feedback.json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
};
