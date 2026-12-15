"""Read-only PubMed and ClinicalTrials.gov tools for first-layer human trial screening."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from urllib.parse import urlencode

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
REGISTRY = "https://clinicaltrials.gov/api/v2/studies"
NCT = re.compile(r"NCT[0-9]{8}")
PMID = re.compile(r"[1-9][0-9]{0,8}")


def fetch(url, params=None):
    if params:
        url += "?" + urlencode(params)
    response = subprocess.run(
        ["curl.exe" if sys.platform == "win32" else "curl", "--disable", "--silent",
         "--show-error", "--fail", "--max-time", "22", "--retry", "2", "--retry-max-time", "40",
         "--max-filesize", "12000000", url],
        capture_output=True, timeout=70,
    )
    if response.returncode:
        raise ValueError("Provider request failed: " + response.stderr.decode(errors="replace")[:400])
    raw = response.stdout
    return raw, {"url": url, "retrievedAt": datetime.now(timezone.utc).isoformat(),
                 "sha256": sha256(raw).hexdigest()}


def body(node):
    return " ".join("".join(node.itertext()).split()) if node is not None else ""


def pubmed_find(query, size=20, offset=0):
    raw, source = fetch(EUTILS + "esearch.fcgi", dict(db="pubmed", term=query, retmode="json",
                        retmax=size, retstart=offset, sort="relevance", tool="belllabs-biotech"))
    result = json.loads(raw)["esearchresult"]
    if result.get("errorlist", {}).get("fieldsnotfound"):
        raise ValueError("PubMed could not resolve a query field")
    count, ids = int(result["count"]), result["idlist"]
    nxt = offset + len(ids)
    return {"source": source, "count": count, "pmids": ids, "queryTranslation": result.get("querytranslation"),
            "warnings": result.get("warninglist", {}), "nextOffset": nxt if ids and nxt < min(count, 10000) else None}


def pubmed_get(ids):
    if not 1 <= len(ids) <= 40 or len(set(ids)) != len(ids) or not all(PMID.fullmatch(i) for i in ids):
        raise ValueError("Supply 1–40 distinct numeric PMIDs")
    raw, source = fetch(EUTILS + "efetch.fcgi", dict(db="pubmed", id=",".join(ids), retmode="xml", tool="belllabs-biotech"))
    root = ET.fromstring(raw)
    records = {}
    for item in root.findall("PubmedArticle"):
        citation = item.find("MedlineCitation")
        pmid = citation.findtext("PMID")
        if pmid not in ids or pmid in records:
            raise ValueError("Unexpected PubMed record identity")
        article = citation.find("Article")
        abstract = " ".join(body(n) for n in article.findall("Abstract/AbstractText"))
        records[pmid] = {"pmid": pmid, "title": body(article.find("ArticleTitle")), "abstract": abstract,
            "identifiers": {n.get("IdType"): n.text for n in item.findall("PubmedData/ArticleIdList/ArticleId")},
            "articleTypes": [body(n) for n in article.findall("PublicationTypeList/PublicationType")],
            "registryMentions": sorted(set(NCT.findall(abstract + " " + body(article.find("DataBankList"))))),
            "related": [{"type": n.get("RefType"), "pmid": n.findtext("PMID")} for n in citation.findall("CommentsCorrectionsList/CommentsCorrections")],
            "url": "https://pubmed.ncbi.nlm.nih.gov/" + pmid + "/"}
    return {"source": source, "records": [records[i] for i in ids if i in records], "missing": [i for i in ids if i not in records]}


def project(study):
    p = study["protocolSection"]
    identity, design = p["identificationModule"], p.get("designModule", {})
    status = p.get("statusModule", {})
    return {"nct": identity["nctId"], "title": identity["briefTitle"], "status": status.get("overallStatus"),
            "lastUpdate": status.get("lastUpdatePostDateStruct", {}).get("date"), "hasResults": study.get("hasResults"),
            "type": design.get("studyType"), "design": design.get("designInfo"), "enrollment": design.get("enrollmentInfo"),
            "eligibility": {k:v for k,v in p.get("eligibilityModule", {}).items() if k in ("minimumAge","maximumAge","sex","stdAges")},
            "arms": p.get("armsInterventionsModule", {}).get("armGroups", []),
            "interventions": p.get("armsInterventionsModule", {}).get("interventions", []),
            "primary": p.get("outcomesModule", {}).get("primaryOutcomes", []), "secondary": p.get("outcomesModule", {}).get("secondaryOutcomes", []),
            "references": p.get("referencesModule", {}).get("references", []), "url": "https://clinicaltrials.gov/study/" + identity["nctId"]}


def trials_find(query, size=20, token=None, field="term"):
    fields = {"term": "query.term", "intervention": "query.intr"}
    if field not in fields or not 1 <= size <= 100:
        raise ValueError("Registry search requires field term or intervention and a page size of 1–100")
    params = {fields[field]: query, "pageSize": size, "countTotal": "true", "fields": "NCTId,BriefTitle,OverallStatus,StudyType,HasResults"}
    if token:
        params["pageToken"] = token
    raw, source = fetch(REGISTRY, params)
    result = json.loads(raw)
    return {"source": source, "count": result.get("totalCount"), "nextToken": result.get("nextPageToken"),
            "records": [{"nct": s["protocolSection"]["identificationModule"]["nctId"],
                         "title": s["protocolSection"]["identificationModule"]["briefTitle"]} for s in result["studies"]]}


def trial_get(nct):
    if not NCT.fullmatch(nct):
        raise ValueError("Supply an NCT identifier")
    raw, source = fetch(REGISTRY + "/" + nct)
    record = project(json.loads(raw))
    if record["nct"] != nct:
        raise ValueError("Registry identity mismatch")
    return {"source": source, "record": record}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["pubmed-search", "pubmed-get", "trials-search", "trial-get"])
    parser.add_argument("value")
    parser.add_argument("--size", type=int, default=20, choices=range(1, 101), metavar="1..100")
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--token")
    parser.add_argument("--field", choices=["term", "intervention"], default="term",
                        help="ClinicalTrials.gov search field (default: term)")
    args = parser.parse_args()
    if not args.value.strip() or len(args.value) > 3000 or not 0 <= args.offset < 10000:
        parser.error("Invalid input text or offset")
    if args.action == "pubmed-search":
        result = pubmed_find(args.value, args.size, args.offset)
    elif args.action == "pubmed-get":
        result = pubmed_get(args.value.split(","))
    elif args.action == "trials-search":
        result = trials_find(args.value, args.size, args.token, args.field)
    else:
        result = trial_get(args.value)
    print(json.dumps(result, ensure_ascii=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, subprocess.TimeoutExpired, ET.ParseError) as exc:
        sys.exit(str(exc))

