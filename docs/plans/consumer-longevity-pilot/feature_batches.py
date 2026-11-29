"""Build the trial, worked formulation, and source-specific diagnostic slices."""
import json
from graph_batches import Batch, PUBLIC, h, slug

def study():
    b=Batch("qualia-study","abstract-42196384","Qualia Life Sciences")
    b.subjects.clear()
    b.node("org","Person","Sarah A Blomquist")
    doc=json.loads((PUBLIC/"abstract-42196384/source.bin").read_bytes())["resultList"]["result"][0]
    title=doc["title"]
    poptext="Seventy-one adults enrolled and 53 (74.6%) provided paired protein samples."
    exposure="Healthy adults aged 45-79 were recruited for a decentralized, single-arm pilot study (NCT06953518) evaluating 2 days of nutraceutical supplementation (Qualia Senolytic)."
    methods=doc["abstractText"].split("Primary outcomes were ")[1].split(". ")[0]
    outcome="No significant changes occurred in primary outcomes."
    sources={r:b.locate(r,q) for r,q in [("trial-span",exposure),("n-span",poptext),("outcome-span",methods),("result-span",outcome)]}
    pub=b.node("paper","Publication",title,publicationKind="ARTICLE")
    trial=b.node("study","Study","NCT06953518 Qualia Senolytic",studyKind="INTERVENTIONAL_SINGLE_GROUP")
    arm=b.node("arm","StudyArm","NCT06953518 Qualia Senolytic single arm",armKey="qualia-senolytic",payloadHash=h(exposure))
    pop=b.node("population","StudyPopulation","NCT06953518 enrolled adults",populationKind="ENROLLED",size=71,minAgeYears=45,maxAgeYears=79,healthyVolunteers=True,payloadHash=h(exposure+poptext))
    comp=b.node("component","InterventionComponent","NCT06953518 Qualia Senolytic intervention",componentRole="ACTIVE",materialTextVerbatim="Qualia Senolytic",durationIso="P2D",payloadHash=h(exposure))
    ov=b.node("outcome","OutcomeDefinition","NCT06953518 primary SASP biomarkers",outcomeKey="primary-sasp-day7",priority="PRIMARY",measureKind="BIOMARKER")
    res=b.node("result","StudyResult","NCT06953518 primary SASP biomarker change",resultKind="OTHER",analysisKind="PRIMARY_PRESPECIFIED",comparisonKind="WITHIN_ARM_CHANGE",statisticalConclusion="NOT_SIGNIFICANT")
    for r,t,a,c in [("study-arm","HAS_ARM",trial,arm),("arm-component","HAS_COMPONENT",arm,comp),("study-pop","HAS_POPULATION",trial,pop),("study-outcome","HAS_OUTCOME",trial,ov),("result-outcome","RESULT_FOR",res,ov),("result-arm","RESULT_FOR_ARM",res,arm)]:
        b.structural(r,t,a,c)
    for r,t,a,c,e in [("publication-study","REPORTS_ON",pub,trial,"trial-span"),("arm-paper","STATED_IN",arm,pub,"trial-span"),("population-paper","STATED_IN",pop,pub,"n-span"),("outcome-paper","STATED_IN",ov,pub,"outcome-span"),("result-paper","STATED_IN",res,pub,"result-span")]:
        b.edge(r,t,a,c,[sources[e]])
        b.props[-1]["assertion"]["basisKind"]="DIRECT_MEASUREMENT"
    b.save()

def formulation():
    b=Batch("timeline-formulation","patent","Amazentis SA")
    start=b.text.index("Example 2: Urolithin A Dosage Form")
    end=b.text.index("Total Capsule Weight",start)+len("Total Capsule Weight\n1100\nmg")
    spec=b.text[start:end]
    loc=b.locate("formula-table",spec,start)
    studyline=next(x for x in b.text.splitlines() if "as described in Example 2 above" in x)
    study=b.locate("investigational-product",studyline)
    material=b.node("material","IngredientMaterial","Urolithin A",materialKind="CHEMICALLY_DEFINED")
    component=b.node("component","InterventionComponent","US11969408B2 Example 3 investigational softgel",componentRole="ACTIVE",materialTextVerbatim="Urolithin A",payloadHash=h(spec+studyline))
    b.edge("administered-material","ADMINISTERS",component,material,[loc,study])
    b.props.append(dict(proposalId="dosage-form",kind="node.upsert",subjectRef=component,properties=dict(dosageForm="soft gel capsule"),asserterRef="org",fieldEvidence=dict(dosageForm=[loc,study])))
    b.save()

def diagnostics():
    for key,src,org,name,alg,kind,entries in [
        ("systemage","systemage","Generation Lab","SystemAge Test + Action Plan","SystemAge","EPIGENETIC_CLOCK",
         [("SystemAge organ and system biological ages","Discover your biological age across 21 body systems",None)]),
        ("glycanage","glycanage","GlycanAge","GlycanAge female sample v3.1","GlycanAge","GLYCAN_CLOCK",
         [("GlycanAge biological age","This means that your immune",4)]),
        ("inside","inside-blood","InsideTracker","InsideTracker Ultimate Plan",None,None,
         [(n,"Ultimate Plan tests up to 48 blood biomarkers",None) for n in ["Insulin","Apolipoprotein B","Glucose","Cortisol","Vitamin D"]]),
    ]:
        b=Batch(key,src,org)
        test=b.node("test","LabTest",name,testKind="ALGORITHM_REPORT" if alg else "PANEL")
        if alg:
            av=b.node("alg","AlgorithmVersion",alg+" vendor implementation ("+name+")",algorithmFamily=alg,familyKey=slug(alg),algorithmKind=kind,realization="VENDOR_IMPLEMENTATION",versionBasis="UNKNOWN")
        for i,(n,match,page) in enumerate(entries):
            if page:
                pages=b.text.split("\f")
                text=pages[page-1]; pos=sum(len(p)+1 for p in pages[:page-1])+text.index(match)
                quote=text[text.index(match):text.index(match)+100]
            else:
                quote=next(x for x in b.text.splitlines() if match in x); pos=b.text.index(quote)
            ref=b.locate("span"+str(i),quote,pos,page)
            m=b.node("metric"+str(i),"Metric",n,metricKind="ALGORITHM_OUTPUT" if alg else "MEASURAND",defaultResultKind="INFERRED" if alg else "MEASURED",definitionSource="VENDOR")
            if alg:
                b.structural("algorithm-output"+str(i),"OUTPUTS_METRIC",av,m)
                b.props.append(dict(proposalId="vendor-scope"+str(i),kind="assertion.relate",subjectRef=test,objectRef=m,asserterRef="org",evidence=[ref],assertion=dict(predicate="CLAIMS_TO_MEASURE",basisKind="MANUFACTURER_CLAIM",validity={})))
            else:
                b.edge("measures"+str(i),"MEASURES_METRIC",test,m,[ref])
        b.save()

if __name__=="__main__":
    study()
    formulation()
    diagnostics()
