"""Build lexical discovery facets on the dated atlas. Unspecified methods and validation stay unknown."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
atlas = here.parents[4] / "docs" / "consumer-evidence-atlas"
profiles = atlas / "diagnostics-market-companies.csv"
signals = {
    "germline variation": r"\b(ancestry|genetics|genotyping|germline|nutrigenetics)\b",
    "epigenetics": r"\b(epigenetic\w*|methylation)\b",
    "protein abundance": r"\b(protein abundance|proteomics?|apob|apolipoprotein|insulin|hemoglobin)\b",
    "glycomics": r"\b(glycan\w*|glycomics)\b",
    "metabolites": r"\b(metabolomics?|metabolites?|glucose|lactate|ketones?)\b",
    "clinical chemistry or hematology": r"\b(clinical chemistry|hematolog\w*|cholesterol|blood glucose|blood count|lipids?)\b",
    "microbiome": r"\bmicrobiom\w*\b",
    "physiological or functional": r"\b(blood pressure|heart rate|cardiac rhythm|ECG|sleep|vascular stiffness|grip strength|VO2)\b",
    "imaging": r"\b(imaging|MRI|ultrasound|radiograph\w*|mammography)\b",
}
def matches(text, taxonomy):
    return [{"facet": name, "matched": match.group()} for name, pattern in taxonomy.items()
            if (match := re.search(pattern, text, re.I))]
roster = []
with profiles.open(encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        body = " ".join(row[k] for k in ("segment", "named_offering", "measurement_or_report_examples"))
        roster.append({
            "operator": row["brand_or_operator"], "offer": row["named_offering"],
            "sourceSegment": row["segment"], "access": row["access_group"],
            "signalCandidates": matches(body, signals) or ["unknown"],
            "specimenCollectionCandidates": matches(body, {"blood spot":r"\b(?:dried )?blood spots?\b",
                "blood":r"\bblood\b", "saliva":r"\bsaliva\b", "urine":r"\burine\b",
                "stool":r"\b(stool|fecal)\b", "breath":r"\bbreath\b", "buccal swab":r"\b(cheek|buccal) swab\b"}) or ["unknown"],
            "outputCandidates": matches(body, {"measured":r"\b(measured|measurement[s]?)\b",
                "calculated":r"\b(calculated|computed)\b", "inferred":r"\b(inferred|estimated|predicted)\b",
                "recommendation":r"\brecommendation[s]?\b"}) or ["unknown"],
            "assayInstrumentVersion":"unknown", "algorithmVersion":"unknown", "validationPopulation":"unknown",
            "use": row["access_group"], "publisher":row["publisher"], "source":row["official_source"],
            "sourceLocator":row["source_locator"], "asOf":row["retrieved"],
        })
counts=Counter(v["facet"] for r in roster for v in r["signalCandidates"] if isinstance(v,dict))
checks={"GlycanAge":("glycomics","calculated"),"TruDiagnostic":("epigenetics","measured"),
        "InsideTracker":("protein abundance",None)}
for company,(signal,output) in checks.items():
    row=next(r for r in roster if r["operator"]==company)
    assert any(isinstance(v,dict) and v["facet"]==signal for v in row["signalCandidates"])
    assert output is None or any(isinstance(v,dict) and v["facet"]==output for v in row["outputCandidates"])
summary={"source":"diagnostics-market-companies.csv","sourceSha256":hashlib.sha256(profiles.read_bytes()).hexdigest(),
    "scope":"Facet discovery candidates from the dated source register. A matched analyte term does not establish a direct assay, assay breadth or method.",
    "rows":len(roster),"knownSignal":sum(r["signalCandidates"]!=["unknown"] for r in roster),
    "bySignal":{k:counts[k] for k in signals}, "unrepresentedSignals":[k for k in signals if not counts[k]],
    "sentinelMatches":list(checks),"pilotRegisterGaps":["Generation Lab/SystemAge has no row in this dated 161-profile register."]}
(here/"diagnostic-facets.json").write_text(json.dumps({"coverage":summary,"profiles":roster},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(summary))
