"""Source-specific links for the Qualia study variant and primary study publications."""
import json
import re
from graph_batches import Batch,PUBLIC,RUN,h

def qualia():
    b=Batch("qualia-bridge","qualia-methods","Qualia Life Sciences")
    b.subjects.clear()
    b.node("org","Person","Sarah A Blomquist")
    begin=b.text.index("4.4. Study Product")
    end=b.text.index("4.5. Protein Level Testing",begin)
    section=b.text[begin:end]
    page=b.text[:begin].count("\f")+1
    witness=b.locate("product-section",section,begin,page)
    product=b.node("product","Product","Qualia Senolytic",productKind="DIETARY_SUPPLEMENT",marketedName="Qualia Senolytic")
    variant=b.node("studyvariant","ProductVariant","Qualia Senolytic NCT06953518 methods section 4.4")
    component=b.node("component","InterventionComponent","NCT06953518 Qualia Senolytic intervention",componentRole="ACTIVE",materialTextVerbatim="Qualia Senolytic",payloadHash=h("Healthy adults aged 45-79 were recruited for a decentralized, single-arm pilot study (NCT06953518) evaluating 2 days of nutraceutical supplementation (Qualia Senolytic)."))
    b.structural("study-formulation","HAS_VARIANT",product,variant)
    b.edge("used-study-edition","ADMINISTERS",component,variant,[witness])
    b.props[-1]["assertion"]["basisKind"]="DIRECT_MEASUREMENT"
    b.save()

def retail():
    b=Batch("timeline-vegan","timeline","Amazentis SA")
    quote=next(x for x in b.text.splitlines() if x.startswith("Take two vegan softgels daily"))
    p=b.node("product","Product","Mitopure vegan softgels",productKind="DIETARY_SUPPLEMENT",marketedName="Mitopure vegan softgels")
    variant=b.node("retail","ProductVariant","Mitopure vegan softgels US storefront 2026-11-24")
    b.structural("retail-edition","HAS_VARIANT",p,variant)
    b.literal("vegan-direction","RECOMMENDS_USE",p,quote,[b.locate("retail-directions",quote)])
    b.save()

def paper(key,pmid,study_kind,fragment):
    b=Batch(key,"abstract-"+str(pmid),"Study authors")
    b.subjects.clear()
    r=json.loads((PUBLIC/f"abstract-{pmid}/source.bin").read_bytes())["resultList"]["result"][0]
    author=r["authorList"]["author"][0]
    b.node("org","Person",author["firstName"]+" "+author["lastName"])
    pub=b.node("publication","Publication",r["title"],publicationKind="ARTICLE")
    study=b.node("study","Study",f"PMID {pmid} study",studyKind=study_kind)
    pos=b.text.lower().index(fragment.lower(),b.text.index('"abstractText"'))
    snippet=b.text[pos:pos+min(320,len(b.text)-pos)].split('",\n')[0]
    ref=b.locate("result-text",snippet,pos)
    b.edge("paper-study","REPORTS_ON",pub,study,[ref])
    b.props[-1]["assertion"]["basisKind"]="DIRECT_MEASUREMENT"
    b.save()

def case_series():
    from pathlib import Path
    inventory=json.loads((Path(__file__).parent/"retrieval/document-inventory.json").read_bytes())["inventory"]["FITZ"]
    capture=PUBLIC/"fitz-reading"
    capture.mkdir(exist_ok=True)
    raw=(PUBLIC/"tru-series-pdf/source.bin").read_bytes()
    text=(RUN/"document-verification/FITZ/text.txt").read_bytes()
    assert h(raw)[7:]==inventory["sourceSha256"] and h(text)[7:]==inventory["textSha256"]
    (capture/"source.bin").write_bytes(raw);(capture/"text.txt").write_bytes(text)
    original=json.loads((PUBLIC/"tru-series-pdf/manifest.json").read_bytes())
    stamp=original.get("at") or original.get("capturedAt")
    if not stamp:
        from datetime import datetime,timezone
        stamp=datetime.fromtimestamp((PUBLIC/"tru-series-pdf/source.bin").stat().st_mtime,timezone.utc).isoformat()
    (capture/"manifest.json").write_text(json.dumps(dict(url=inventory["url"],at=stamp,sourceSha256=h(raw)[7:],textSha256=h(text)[7:])),encoding="utf8")
    b=Batch("truage-case-series","fitz-reading","Study authors")
    b.subjects.clear()
    b.node("org","Person","Kara N Fitzgerald")
    pub=b.node("pub","Publication","Fitzgerald et al., Aging 2023, doi:10.18632/aging.204602",publicationKind="ARTICLE")
    study=b.node("study","Study","Six-person eight-week Horvath DNAmAge intervention series",studyKind="CASE_SERIES")
    ref=b.locate("limitation","lack of a control group",page=4)
    b.edge("publication-study","REPORTS_ON",pub,study,[ref]);b.props[-1]["assertion"]["basisKind"]="DIRECT_MEASUREMENT"
    b.save()

if __name__=="__main__":
    qualia()
    retail()
    case_series()
    for key,num,kind,phrase in [
        ("timeline-walk",35050355,"INTERVENTIONAL_RANDOMIZED","Although the improvements"),
        ("timeline-power",35584623,"INTERVENTIONAL_RANDOMIZED","primary endpoint"),
        ("niagen-study",31278280,"INTERVENTIONAL_RANDOMIZED","dose-dependently"),
        ("basis-study",29184669,"INTERVENTIONAL_RANDOMIZED","approximately 40%"),
        ("basis-muscle",35998039,"INTERVENTIONAL_RANDOMIZED","muscle injury"),
        ("glycan-study",24325898,"CROSS_SECTIONAL","four European populations"),
        ("inside-study",30279436,"OBSERVATIONAL_COHORT","1032 generally healthy individuals"),
        ("glycan-estradiol",33049709,"OTHER","36 healthy young women"),
        ("niagen-arts",37927483,"CASE_REPORT","fourth Arts syndrome patient"),
    ]: paper(key,num,kind,phrase)
