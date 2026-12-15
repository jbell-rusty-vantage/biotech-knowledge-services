"""Prepare the five source-scoped result records for the v2.4.0 canonical fixture."""
import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from prepare import FIXTURE, ROOT, SCRATCH, article_locator

RELEASE = "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
RUN = "canonical-jensen-results-v2"
FIG3 = "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/73a1/9675477/667b88cf4c1f/jciinsight-7-158314-g191.jpg"
FIG3_HASH = "c5d50fe43e5cfd0bb838f709d7e58cb6501d627a5498b9265362732c642a4af5"
OUTPUT = SCRATCH / "results-v2"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source(ref, kind, uri, date, raw, expected, locators):
    if sha(raw) != expected:
        raise ValueError(f"Original byte digest mismatch: {ref}")
    return dict(ref=ref, source=dict(sourceKind=kind, canonicalUri=uri),
                snapshot=dict(contentHash="sha256:"+expected, contentHashBasis="RAW_BYTES",
                              observedAt=date, retrievedAt=date, captureCompleteness="COMPLETE"),
                locators=locators)


def make_intent():
    pin = json.loads((ROOT/"schema/pinned/PIN.json").read_bytes())
    assert (pin["releaseId"], pin["schemaReleaseDigest"]) == ("biotech-schema-v2.4.0", RELEASE)
    asset = FIXTURE["assets"]["article"]
    raw = next(p.read_bytes() for p in sorted((ROOT/".scratch/trial-inspection").glob("NCT03754842-*/article.xml"))
               if sha(p.read_bytes()) == asset["sha256"])
    article = ET.fromstring(raw)
    assert article.findtext(".//article-meta/article-id[@pub-id-type='pmid']") == "35998039"
    assert FIG3.split("/pmc/")[1].encode() in raw
    locs = [
        article_locator(article,"chemistry","panel3a","NRPT supplementation significantly","(Figure 3A).","3A"),
        article_locator(article,"chemistry","panel3b","In skeletal muscle,","(Figure 3B).","3B"),
        article_locator(article,"function","panel4d","Functional recovery,","(Figure 4D).","4D"),
        article_locator(article,"F3-caption","caption3"),
        article_locator(article,"F4-caption","caption4"),
    ]
    texts = {item["ref"]:item["exact"] for item in locs}
    assert "significantly increased whole blood levels of NAD+" in texts["panel3a"]
    assert "were not affected by NRPT supplementation" in texts["panel3b"]
    assert "increased in response to injury" in texts["panel3b"]
    assert "Both MVC and RFD were decreased after injury with no effect of the supplementation" in texts["panel4d"]
    assert "P < 0.05 between groups" in texts["caption3"] and "P < 0.05 vs. Pre" in texts["caption3"]

    # The first NAD+ plot in each panel is a distinct analyte. Coordinates on the captured
    # 764 x 313 rendition are half-open XYXY in original pixels. Figure 3B marks 8dpi vs Pre.
    def region(ref, panel, xyxy):
        return dict(ref=ref, selectorKind="BOUNDING_BOX", selector=dict(
            basis="source-image-pixels/v1", figure="3", panel=panel, analyte="NAD+",
            imageSize=[764,313], bboxXYXY=xyxy, origin="top-left", bounds="half-open"))
    image = (OUTPUT/"jensen-figure-3.jpg").read_bytes()
    reg_asset = FIXTURE["assets"]["registry"]
    reg_raw = next(p.read_bytes() for p in sorted((ROOT/".scratch/trial-inspection").glob("NCT03754842-*/registry.json"))
                   if sha(p.read_bytes()) == reg_asset["sha256"])
    registry = json.loads(reg_raw)["protocolSection"]
    assert registry["identificationModule"]["nctId"] == "NCT03754842"
    matches = [(i,row["description"]) for i,row in enumerate(registry["outcomesModule"]["secondaryOutcomes"])
               if row["measure"] == "Muscle strength" and "maximal voluntary contraction of the m. quadriceps femoris" in row["description"]]
    assert len(matches) == 1
    idx, mvc_definition = matches[0]
    sources = [
        source("paper","API",asset["uri"],asset["capturedAt"],raw,asset["sha256"],locs),
        source("fig3","IMAGE",FIG3,"2026-12-03T03:34:19.562Z",image,FIG3_HASH,
               [region("blood-plot","A",[0,0,177,152]), region("muscle-plot","B",[355,0,495,153])]),
        source("registry","API",reg_asset["uri"],reg_asset["capturedAt"],reg_raw,reg_asset["sha256"],[
            dict(ref="registry-mvc",selectorKind="JSON_POINTER",exact=mvc_definition,
                 selector=dict(basis="raw-json/v1",pointer=f"/protocolSection/outcomesModule/secondaryOutcomes/{idx}/description"))]),
    ]
    subjects = []
    new_uids, existing_uids, proposals = [], [], []
    def existing(ref, typ, uid):
        subjects.append(dict(ref=ref, mode="resolved", nodeType=typ, uid=uid))
        existing_uids.append(uid)
    def create(ref, typ, token, label, props):
        suffix = "jensen-35998039-"+ref
        subjects.append(dict(ref=ref, mode="new", nodeType=typ, name=label, uidSegment=suffix,
                             properties=props, onMatch="fail"))
        new_uids.append("hu:"+token+":"+suffix)
    for ref, typ, uid in [
        ("study","Study","hu:study:nct03754842"),
        ("publication","Publication","hu:publication:pmid-35998039"),
        ("nrpt","StudyArm","hu:study-arm:nct03754842-nrpt"),
        ("placebo","StudyArm","hu:study-arm:nct03754842-placebo"),
        ("mvc","OutcomeDefinition","hu:outcome-definition:nct03754842-strength-20201105")
    ]:
        existing(ref,typ,uid)

    def structural(rel, left, right):
        proposals.append(dict(proposalId=f"{left}-{rel.lower()}-{right}", kind="edge.structural",
                              relationshipType=rel, fromRef=left,toRef=right))
    def stated(ref, evidence):
        proposals.append(dict(proposalId="paper-states-"+ref,kind="edge.assert",relationshipType="STATED_IN",
                              fromRef=ref,toRef="publication",asserterRef="publication",evidence=evidence,
                              assertion=dict(speechAct="STATES",basisKind="DIRECT_MEASUREMENT",validity={})))

    for ref,label,kind,source_ref,interval in [
        ("blood","Whole-blood NAD+ during the Jensen intervention","BIOMARKER","panel3a","Pre, injury day, and 8 days after injury"),
        ("muscle","Bulk skeletal muscle NAD+ before and after injury","BIOMARKER","panel3b","Pre and 8 days after injury"),
        ("rfd","Quadriceps rate of force development over recovery visits","PERFORMANCE_OUTCOME","panel4d","Scheduled recovery measurements at 50 and 70 degrees"),
    ]:
        create(ref,"OutcomeDefinition","outcome-definition",label,dict(priority="UNDETERMINED",
               outcomeKey=f"{ref}-nad-jensen-visits" if ref != "rfd" else "rfd-knee-extension-recovery-visits",
               timepoint=interval,measureKind=kind))
        structural("HAS_OUTCOME","study",ref)
        stated(ref,[source_ref,("caption4" if ref == "rfd" else "caption3")])

    def result(ref, outcome, name, source_ref, contrast, conclusion, timing, support):
        props = dict(resultKind="OTHER",analysisKind="UNDETERMINED",comparisonKind=contrast,
                     statisticalConclusion=conclusion,resultText=texts[source_ref],timepointText=timing)
        if contrast == "BETWEEN_ARM":
            props["comparatorArmKey"] = "placebo"
        create(ref,"StudyResult","study-result",name,props)
        structural("RESULT_FOR",ref,outcome)
        for arm in ("nrpt","placebo"):
            structural("RESULT_FOR_ARM",ref,arm)
        stated(ref,[source_ref,*support])

    result("blood-between","blood","Whole-blood NAD+ increased with NRPT versus placebo",
           "panel3a","BETWEEN_ARM","SIGNIFICANT","Injury day and day 8 after injury",["blood-plot","caption3"])
    result("muscle-between","muscle","No detected NRPT effect on bulk skeletal muscle NAD+",
           "panel3b","BETWEEN_ARM","NOT_SIGNIFICANT","Pre and 8 days after injury",["muscle-plot","caption3"])
    result("muscle-time","muscle","Bulk skeletal muscle NAD+ increased at day 8 after injury versus Pre",
           "panel3b","TIME_EFFECT_ACROSS_ARMS","SIGNIFICANT","8 days after injury versus Pre",["muscle-plot","caption3"])
    for outcome,metric in [("mvc","maximal voluntary contraction"),("rfd","rate of force development")]:
        result(outcome+"-between",outcome,"No detected NRPT effect on quadriceps "+metric,
               "panel4d","BETWEEN_ARM","NOT_SIGNIFICANT","Scheduled measurements after injury at 50 and 70 degrees",
               ["caption4", *([dict(locator="registry-mvc",role="CONTEXT")] if outcome == "mvc" else [])])
    # First native result capture; no replacement of prior source or domain attributes.
    return dict(schemaVersion="biotech-knowledge-intent.v2", intentId=RUN,
                context=dict(actor=dict(kind="agent",id="codex-jensen-local"),activityKind="INGESTION",
                             run=dict(system="codex-harness",runId=RUN)),
                pins=dict(schemaReleaseDigest=RELEASE,policyVersion="bks-admission-policy/v1",
                          workspaceFingerprint=json.loads((ROOT/"workspace/manifest.json").read_bytes())["workspaceFingerprint"]),
                basis=dict(creationOnly=dict(reason="First native Jensen results; source, existing study, arms, publication and registered strength outcome checked on the dedicated graph. No earlier assertion is superseded.",
                                             expectPresent=existing_uids,expectAbsent=new_uids)),
                defaults=dict(privacyClass="PUBLIC"),sources=sources,subjects=subjects,proposals=proposals)


if __name__ == "__main__":
    intent = make_intent()
    file = OUTPUT/"intent.json"
    content = json.dumps(intent,ensure_ascii=False,indent=2).encode()
    if file.exists() and file.read_bytes() != content:
        raise SystemExit("Prior result intent differs. Prepare a new version for a separately reviewed correction.")
    file.write_bytes(content)
    print(f"{len(intent['proposals'])} proposals, {len(intent['basis']['creationOnly']['expectAbsent'])} fresh domain identities, {sha(content)}")

