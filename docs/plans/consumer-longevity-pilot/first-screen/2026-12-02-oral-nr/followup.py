"""Resolve high-impact registrations and source links omitted by the broad search."""
import json
import time
from capture import HERE, CACHE, save, source


if __name__ == "__main__":
    items = {}
    for nct in ("NCT04990869","NCT03568968","NCT03816020","NCT05344404","NCT05517122",
                "NCT04809974","NCT03912220","NCT03482167","NCT03423342","NCT03727646"):
        item = source.trial_get(nct)
        save(CACHE/(nct+".json"),item)
        record = item["record"]
        items[nct] = {**item["source"],"title":record["title"],"references":[r for r in record["references"] if r.get("type")=="RESULT"],
                      "enrollment":record["enrollment"],"eligibility":record["eligibility"]}
        time.sleep(.4)
    query = '("nicotinamide riboside"[tiab] AND ("heart failure"[tiab] OR "brain NAD"[tiab] OR "cerebral NAD"[tiab])) AND (oral[tiab] OR supplementation[tiab] OR randomized[tiab])'
    page = source.pubmed_find(query,100)
    items["query"] = {"query":query,**page}
    records = []
    for i in range(0,len(page["pmids"]),40):
        time.sleep(.4)
        records.append(source.pubmed_get(page["pmids"][i:i+40]))
    save(CACHE/"followup-pubmed.json", records)
    items["articles"] = [{"source":b["source"],"records":[{k:p[k] for k in ("pmid","title","url","registryMentions")} for p in b["records"]]} for b in records]
    save(HERE/"followup.json",items)
