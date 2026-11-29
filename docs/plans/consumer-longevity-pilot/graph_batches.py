"""Build source-located BKS proposals from retained public captures. Run from BKS."""
import hashlib
import json
import re
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / ".scratch/consumer-longevity-pilot"
PUBLIC = RUN / "public"
PIN = json.loads((ROOT / "schema/pinned/PIN.json").read_text())
PROOF = json.loads(Path(__file__).with_name("document-proof.json").read_text())

def h(s):
    return "sha256:" + hashlib.sha256(s.encode() if isinstance(s,str) else s).hexdigest()

def slug(name):
    return re.sub("[^a-z0-9]+","-",name.lower()).strip("-")[:75]

class Batch:
    def __init__(self, key, source, org):
        self.key = key
        self.subjects = []
        self.props = []
        self.locs = []
        if source == "DXR04":
            self.text = (RUN/source/(PROOF["textVersionHash"]+".md")).read_bytes().decode()
            raw = (RUN/source/"source.pdf").read_bytes()
            assert h(raw)[7:] == PROOF["sourceSha256"] and h(self.text)[7:] == PROOF["textVersionHash"]
            meta = dict(url=PROOF["source"],at=datetime.fromtimestamp((RUN/source/"source.pdf").stat().st_mtime,timezone.utc).isoformat(),sourceSha256=h(raw)[7:])
            kind = "PDF"
        else:
            path = PUBLIC/source
            meta = json.loads((path/"manifest.json").read_text())
            self.text = (path/"text.txt").read_bytes().decode()
            assert h(self.text)[7:] == meta["textSha256"] and h((path/"source.bin").read_bytes())[7:] == meta["sourceSha256"]
            kind = "API" if source.startswith(("abstract-","label-")) else "PDF" if meta["url"].endswith(".pdf") else "WEB_PAGE"
        self.source = dict(ref="source",source=dict(canonicalUri=meta["url"],sourceKind=kind),snapshot=dict(
            retrievedAt=meta["at"],observedAt=meta["at"],contentHash="sha256:"+meta["sourceSha256"],contentHashBasis="RAW_BYTES",
            canonicalProjectionHash=h(self.text),captureCompleteness="COMPLETE"),locators=self.locs)
        self.node("org","Organization",org,entityKind="LEGAL_ENTITY")

    def node(self,ref,typ,name,**props):
        self.subjects.append(dict(ref=ref,mode="new",nodeType=typ,name=name,uidSegment=slug(name),properties=props,onMatch="use_existing"))
        return ref

    def locate(self,ref,quote,start=None,page=None):
        if start is None:
            start=self.text.index(quote)
        assert self.text[start:start+len(quote)]==quote
        end=start+len(quote)
        sel=dict(basis="text-version/"+h(self.text)[7:],type="TextQuoteSelector",exact=quote,
                 refinedBy=dict(type="TextPositionSelector",start=start,end=end))
        self.locs.append(dict(ref=ref,selectorKind="PDF_TEXT" if page else "TEXT_QUOTE",selector=sel,
            exact=quote,startOffset=start,endOffset=end,**({"page":page} if page else {})))
        return ref

    def edge(self,id,typ,a,b,evidence,**props):
        self.props.append(dict(proposalId=id,kind="edge.assert",relationshipType=typ,fromRef=a,toRef=b,
            asserterRef="org",evidence=evidence,assertion=dict(speechAct="STATES",basisKind="MANUFACTURER_CLAIM",validity={}),edgeProperties=props))

    def structural(self,id,typ,a,b):
        self.props.append(dict(proposalId=id,kind="edge.structural",relationshipType=typ,fromRef=a,toRef=b))

    def literal(self,id,pred,sub,value,evidence):
        self.props.append(dict(proposalId=id,kind="assertion.literal",subjectRef=sub,asserterRef="org",value=dict(valueString=value),
                          evidence=evidence,assertion=dict(predicate=pred,speechAct="STATES",basisKind="MANUFACTURER_CLAIM",validity={})))

    def save(self):
        intent = dict(schemaVersion="biotech-knowledge-intent.v2",intentId="longevity-"+self.key,
            pins=dict(schemaReleaseDigest=PIN["schemaReleaseDigest"],policyVersion="bks-admission-policy/v1"),
            context=dict(actor=dict(kind="agent",id="codex-pilot-review"),run=dict(system="codex-harness",runId="local-pilot-"+self.key),activityKind="INGESTION"),
            basis=dict(creationOnly=dict(reason="First local curator batch for this source edition; resolve stable identities before applying.")),
            sources=[self.source],subjects=self.subjects,proposals=self.props)
        path=RUN/"intents"/(self.key+".json")
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(json.dumps(intent,ensure_ascii=False,indent=2).encode())

def label(key,num):
    source="label-"+str(num)
    d=json.loads((PUBLIC/source/"source.bin").read_bytes())
    batch=Batch(key,source,d["contacts"][0]["contactDetails"]["name"])
    name=d["fullName"]
    product=batch.node("product","Product",name,productKind="DIETARY_SUPPLEMENT",marketedName=name)
    variant=batch.node("variant","ProductVariant",name+" "+d["productVersionCode"]+" DSLD "+str(num))
    pack=batch.node("pack","Package",name+" "+d["netContents"][0]["display"]+" DSLD "+str(num),packageKind="CONTAINER")
    lv=batch.node("label","LabelVersion",f"{name} DSLD {num}",panelKind="SUPPLEMENT_FACTS",contentDigest=h(batch.text),compositionDigest=h(json.dumps(d["ingredientRows"],sort_keys=True)))
    batch.structural("has-variant","HAS_VARIANT",product,variant)
    batch.structural("package","HAS_PACKAGE",variant,pack)
    batch.edge("edition","HAS_LABEL_VERSION",pack,lv,[batch.locate("edition",f'"id": {num}')])
    for i,row in enumerate(d["ingredientRows"],1):
        if key=="timeline-label" and row["name"]!="Mitopure": continue
        forms=[f["name"] for f in row["forms"]]
        material="Nicotinamide riboside chloride" if num==323170 else "Urolithin A" if num==325596 else row["name"]+(" ("+", ".join(forms)+")" if forms else "")
        mat=batch.node("m"+str(i),"IngredientMaterial",material,materialKind="CHEMICALLY_DEFINED" if num in (323170,325596) or i in (1,6,8) else "MATERIAL_MIXTURE" if i in (2,3,9) else "BOTANICAL_PREPARATION")
        quote=json.dumps(row,ensure_ascii=False,indent=2)
        # Recreate the exact indentation in the stored JSON rendition.
        quote="\n".join("    "+s for s in quote.splitlines())
        span=batch.locate("line"+str(i),quote)
        q=row["quantity"][0]
        batch.edge("component"+str(i),"DECLARES_COMPONENT",lv,mat,[span],orderIndex=i,lineRole="DIETARY_INGREDIENT",
                   amount=q["quantity"],unitCode=q["unit"],massBasis="MATERIAL_AS_IS",amountBasis="PER_SERVING",amountReferent="AS_NAMED")
    for s in d["statements"]:
        if "Suggested/Recommended" in s["type"]:
            exact=json.dumps(s["notes"],ensure_ascii=False)[1:-1]
            batch.literal("recommended-use","RECOMMENDS_USE",product,s["notes"],[batch.locate("directions",exact)])
            break
    batch.save()

def main():
    for key,num in [("qualia",320866),("timeline-label",325596),("niagen",323170)]:
        label(key,num)
    b=Batch("basis","basis","Elysium Health")
    quote=next(x for x in b.text.splitlines() if "Nicotinamide Riboside Chloride" in x and "250 mg" in x)
    loc=b.locate("facts",quote)
    lv=b.node("label","LabelVersion","Basis two-capsule facts captured 2026-11-24",panelKind="SUPPLEMENT_FACTS",contentDigest=h(b.text),compositionDigest=h(quote))
    for i,(name,amount) in enumerate([("Nicotinamide riboside chloride",250),("Pterostilbene",50)],1):
        ref=b.node("m"+str(i),"IngredientMaterial",name,materialKind="CHEMICALLY_DEFINED")
        b.edge("component"+str(i),"DECLARES_COMPONENT",lv,ref,[loc],orderIndex=i,lineRole="DIETARY_INGREDIENT",amount=amount,unitCode="mg",massBasis="MATERIAL_AS_IS",amountBasis="PER_SERVING",amountReferent="AS_NAMED")
    b.save()
    b=Batch("truage","DXR04","TruDiagnostic")
    w=PROOF["locatorWitness"]
    loc=b.locate("row",w["quote"],w["startOffset"],16)
    ber=b.node("material","ChemicalSubstance","Berberine")
    b.literal("vendor-row","RECOMMENDS_USE",ber,"Listed as an option in the HbA1c row of the Advanced TruAge sample report.",[loc])
    b.save()

if __name__=="__main__":
    main()
