"""Resolve panel lines to the versioned source; persist unresolved or conditional rows."""
import csv
import json
import re
from itertools import islice
import pymupdf
from graph_batches import Batch, PROOF, ROOT, RUN, h

ATLAS=ROOT.parent/"docs/consumer-evidence-atlas"

def groups(rows,size):
    rows=iter(rows)
    while part:=list(islice(rows,size)):
        yield part

def build(family,source,org,title,rows):
    resolved=[]
    for seq,part in enumerate(groups(rows,16),1):
        b=Batch(f"{family}-panel-{seq}",source,org)
        b.node("test","LabTest",title,testKind="PANEL" if family=="inside" else "ALGORITHM_REPORT")
        for i,(name,quote,offset,page,role) in enumerate(part):
            ref=b.locate("row"+str(i),quote,offset,page)
            b.node("m"+str(i),"Metric",name,metricKind={"INFERRED":"ALGORITHM_OUTPUT","MEASURED":"MEASURAND","CALCULATED":"CALCULATED_QUANTITY"}[role],defaultResultKind=role,definitionSource="VENDOR")
            b.props.append(dict(proposalId="scope"+str(i),kind="assertion.relate",subjectRef="test",objectRef="m"+str(i),asserterRef="org",evidence=[ref],
                                assertion=dict(predicate="CLAIMS_TO_MEASURE",basisKind="MANUFACTURER_CLAIM",validity={})))
            resolved.append(dict(batch=b.key,metric=name,page=page,reportedRole=role))
        b.save()
    return resolved

def main():
    b=Batch("probe","DXR04","TruDiagnostic")
    with pymupdf.open(RUN/"DXR04/source.pdf") as pdf:
        pages=[re.sub(r"\s+"," ",p.get_text()).casefold() for p in pdf]
    resolved=[]; held=[]
    with (ATLAS/"diagnostics-panels.csv").open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row["company"]!="TruDiagnostic":continue
            name=row["source_label"]; page=int(re.search(r"p\. (\d+)",row["source_location"]).group(1))
            if name.casefold() not in pages[page-1]:
                held.append([name,page,"label text not recovered on stated PDF page"]);continue
            # Match PDF page and source text independently; repeated names in the rendition
            # require an occurrence on this page, so use a page-coordinate projection.
            resolved.append((name,page))
    # A separate PDF text version avoids assigning Firecrawl offsets to a PDF page.
    from capture_public import OUT
    p=OUT/"dxr04-pdf"
    p.mkdir(exist_ok=True)
    raw=(RUN/"DXR04/source.pdf").read_bytes()
    with pymupdf.open(stream=raw,filetype="pdf") as pdf:
        segments=[re.sub(r"\s+"," ",page.get_text()).strip() for page in pdf]
    text="\f".join(segments)
    (p/"source.bin").write_bytes(raw)
    (p/"text.txt").write_bytes(text.encode())
    (p/"manifest.json").write_text(json.dumps(dict(url=PROOF["source"],at=b.source["snapshot"]["retrievedAt"],sourceSha256=h(raw)[7:],textSha256=h(text)[7:],parser="PyMuPDF "+pymupdf.VersionBind+" page whitespace folding")),encoding="utf8")
    proofs=[]
    for name,page in resolved:
        segment=segments[page-1]; pos=segment.lower().index(name.lower())
        # Carry local table/header context with a short span, retaining exact character basis.
        start=max(0,pos-20);end=min(len(segment),pos+len(name)+45)
        proofs.append(("Advanced TruAge "+name+" (methylation-derived)",segment[start:end],sum(len(s)+1 for s in segments[:page-1])+start,page,"INFERRED"))
    entries=build("truage","dxr04-pdf","TruDiagnostic","Advanced TruAge Xtra sample 2026-11-02",proofs)
    b=Batch("probe","inside-panel","InsideTracker")
    rows=[]; used=set()
    with (ATLAS/"diagnostics-panel-extensions.csv").open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row["offering"]!="Ultimate blood panel":continue
            name=row["source_label"]
            lines=[s for s in b.text.splitlines() if s.casefold().startswith(name.casefold())]
            if not lines or any(q in " ".join(lines).lower() for q in ["only","add-on","female","male"]):
                held.append([name,None,"conditional or unmatched membership; see vendor listing"]);continue
            if name in used:continue
            used.add(name)
            if name in ("Insulin","Glucose","Cortisol","Vitamin D","Apolipoprotein B (ApoB)"):continue
            # The menu does not specify if each concentration is directly assayed or estimated.
            if any(q in name.lower() for q in ("ldl","free testosterone","transferrin saturation","mean cell","mean corpuscular","distribution width","mean platelet","total iron binding")):
                held.append([name,None,"assay versus calculation undisclosed in this listing"]);continue
            rows.append((name,lines[0],b.text.index(lines[0]),None,"MEASURED"))
    entries+=build("inside","inside-panel","InsideTracker","InsideTracker Ultimate Plan",rows)
    b=Batch("probe","glycanage","GlycanAge")
    rows=[]
    for name in ["Glycan Shield (S)","Glycan Youth (G2)","Glycan Mature (G0)","Glycan Median (G1)","Glycan Bisection (B)"]:
        pos=b.text.rindex(name); end=b.text.index("\n",b.text.index("\n",pos)+1)
        rows.append((name,b.text[pos:end],pos,b.text[:pos].count("\f")+1,"CALCULATED"))
    entries+=build("glycanage","glycanage","GlycanAge","GlycanAge female sample v3.1",rows)
    (RUN/"panel-membership.json").write_text(json.dumps(dict(staged=entries,held=held),indent=2),encoding="utf8")
    print("Staged",len(entries),"held",len(held))

if __name__=="__main__":
    main()
