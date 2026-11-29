"""Extract public catalog listings and named edition members from the dated local captures."""
import csv
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
PUBLIC = HERE.parents[3]/".scratch/consumer-longevity-pilot/public"
def load(key,file): return json.loads((PUBLIC/key/file).read_bytes())
def content(key): return (PUBLIC/key/"text.txt").read_text(encoding="utf8")
def manifest(key): return load(key,"manifest.json")

offers = []
members = []
def offer(company,name,link,state,key,variants=""):
    offers.append(dict(company=company,listing=name,url=link,availability=state,variants=variants,source=key))
def member(company,edition,name,role,key,locator,detail=""):
    members.append(dict(company=company,edition=edition,member=name,role=role,detail=detail,source=key,locator=locator))
def shopify(company,key):
    for p in load(key,"source.bin")["products"]:
        host=manifest(key)["url"].split("/products.json")[0]
        variants=" | ".join(v["title"]+(" [unavailable]" if not v["available"] else "") for v in p["variants"])
        offer(company,p["title"],host+"/products/"+p["handle"],"available variant" if any(v["available"] for v in p["variants"]) else "no available variant",key,variants)
def links(company, keys, pattern):
    result={}
    for key in keys:
        for name,uri in load(key,"links.json"):
            parts=urlsplit(uri)
            path=parts.path
            if not re.search(pattern,path): continue
            path=path.removesuffix("-bogo")
            link=urlunsplit((parts.scheme,parts.netloc,path,"",""))
            human=path.split("/")[-1].replace("-"," ")
            if 2 < len(name) < 50 and not re.search("shop now|buy now|view all|shop all",name,re.I): human=name
            if link not in result or len(result[link][0])<2: result[link]=(human,key)
    for link,(name,key) in result.items(): offer(company,name,link,"linked catalog listing; stock unchecked",key)
for company,key in [("niagen","niagen-shop"),("elysium","elysium-shop"),("trudiagnostic","tru-shop"),("insidetracker","inside-shop")]:
    shopify(company,key)
links("qualia",["qualia-shop","qualia-bundles"],r"^/shop/qualia-[^/]+$")
links("timeline",["timeline-shop","timeline-bundles","timeline-samples","timeline-accessories","timeline-skincare","timeline-skin-all"],r"/products/[^/]+$")
for plan in ["One-time kit","Subscription kit"]:
    offer("generation-lab",plan,manifest("systemage")["url"],"purchase option displayed","systemage","Female or male kit exterior; report uses account sex")
for plan in ["One-off test","Two-test bundle","Every six months","Every twelve months"]:
    offer("glycanage",plan,manifest("glycan-plans")["url"],"storefront indexed plan; checkout unchecked","glycan-plans")
for comp,num in [("qualia",320866),("niagen",323170),("timeline",325596)]:
    key=f"label-{num}"
    for row in load(key,"source.bin")["ingredientRows"]:
        q=row["quantity"][0]
        forms=[f["name"] for f in row["forms"]]
        role="nutritional label line" if row["name"] in ["Calories","Total Fat","Saturated Fat","Sodium"] else "declared active"
        member(comp,f"DSLD {num}",row["name"],role,key,"ingredientRows order "+str(row["order"]),
               f"{q['quantity']} {q['unit']} per {q['servingSizeQuantity']} {q['servingSizeUnit']}"+("; "+" / ".join(forms) if forms else ""))
for name,qty in [("Nicotinamide riboside chloride","250 mg"),("Pterostilbene","50 mg")]:
    member("elysium","Basis US supplement facts",name,"declared active","basis","Supplement Facts",qty+" per two vegetarian capsules")
for i in range(3):
    clock=["OMICmAge","DunedinPACE","SYMPHONYAge"][i]
    member("trudiagnostic","TruAge public US FAQ",clock,"inferred clock output","truage","Which biomarkers are tested with TruAge?")
lines=content("truage").splitlines()
start=lines.index("Which biomarkers are tested with TruAge?")
idx=next(i for i in range(start,len(lines)) if "clinical measures:" in lines[i])
for name in lines[idx].split("clinical measures:",1)[1].strip().rstrip(".").replace(", and ",", ").split(", "):
    member("trudiagnostic","TruAge public US FAQ",name,"OMICmAge named clinical or molecular target","truage","Which biomarkers are tested with TruAge? / OMICmAge","DNA methylation proxies. Direct assay of this target in the retail specimen is unproven.")
for i in range(idx+1,lines.index("How does TruAge measure biological age?")):
    if not lines[i].startswith(": "): continue
    system=lines[i-1]
    for item in lines[i][2:].split(", "):
        member("trudiagnostic","TruAge public US FAQ",item,"SYMPHONYAge phenotype or clinical variable","truage","Which biomarkers are tested with TruAge? / "+system,"Vendor-described system membership; clock development target or correlate, not demonstrated customer measurement.")
for site in dict.fromkeys(re.findall(r"\bcg\d{8}\b",content("system-science"))):
    member("generation-lab","SystemAge sex-specific 21-system edition",site,"candidate CpG shown in public visualization","system-science","Not All Biomarkers Are Created Equal / animated grid","Unconfirmed individual panel membership and organ assignment.")
display=(PUBLIC/"system-display-0/source.bin").read_text(encoding="utf8")
for section in re.split(r'\{id:"[^"]+",systemName:"',display)[1:]:
    system=section.split('"',1)[0]
    roster=section.split("biomarkers:[",1)
    if len(roster)!=2: continue
    disclosed=roster[1].split("]}",1)[0]
    for cpg,gene in re.findall(r'cpg:"(cg\d{8})",gene:"([^"]+)"',disclosed):
        member("generation-lab","SystemAge biomarker directory",cpg,"public example mapped to a system","system-display-0",system,gene+"; vendor example. No per-customer assay readback.")
panel=BeautifulSoup((PUBLIC/"inside-panel/source.bin").read_bytes(),"html.parser")
for group in panel.select("ul"):
    for item in group.select("li"):
        marker=item.get_text(" ",strip=True)
        category=group.find_previous_sibling().get_text(" ",strip=True)
        member("insidetracker","US Ultimate",marker,"support-listed blood-panel metric","inside-panel",category,"Sex, geography and optional add-on limitations are retained in the verbatim name. Specific direct or calculated method unreported.")
for name,page in [("S",13),("G2",14),("G0",15),("G1",16),("B",17)]:
    member("glycanage","Female sample report v3.1",name,"calculated relative glycan feature","glycanage",f"page {page}")
for name,page in [("Biological age",4),("Biological age rank",5)]:
    member("glycanage","Female sample report v3.1",name,"algorithm output","glycanage",f"page {page}")
for i in range(1,28):
    member("glycanage","Female sample report v3.1",f"Peak {i}","analytical peak ordinal","glycanage","page 37","Report discloses 27 peaks. Individual chemical identities and index weights unreported here.")
def write_csv(name, rows):
    with (HERE/name).open("w",encoding="utf8",newline="") as f:
        writer=csv.DictWriter(f,rows[0].keys(),lineterminator="\n")
        writer.writeheader(); writer.writerows(rows)
write_csv("offers.csv",offers)
write_csv("members.csv",members)
keys=sorted({r["source"] for r in offers+members} | {"system-faq","system-biomarkers","trucase","inside-ultimate","inside-storefront","inside-shop-page2","tru-storefront","glyco-dia","niagen-history","qualia-company","patent"} | {p.name for p in PUBLIC.glob("cases-*") if (p/"manifest.json").exists()})
(HERE/"sources.json").write_text(json.dumps([manifest(key) for key in keys],indent=2)+"\n",encoding="utf8")
for c in dict.fromkeys([r["company"] for r in offers]):
    print(c, sum(r["company"]==c for r in offers),"listings",sum(r["company"]==c for r in members),"membership rows")
