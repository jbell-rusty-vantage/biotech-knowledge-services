"""Replay public, read-only source discovery. Raw custody stays in ignored local storage."""
from hashlib import sha256
from pathlib import Path
import json
import sys
import time

HERE = Path(__file__).resolve().parent
BKS = HERE.parents[4]
CACHE = BKS / ".scratch" / "oral-nr-2026-12-02"
sys.path.insert(0, str(BKS / "scripts"))
import trial_sources as source


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    tmp.replace(path)


TERM = '("nicotinamide riboside"[tiab] OR NIAGEN[tiab] OR NRPT[tiab] OR EH301[tiab] OR "Qualia NAD"[tiab])'
QUERIES = {
    "pubmed_product": ('pm', '("Qualia NAD"[All Fields] OR "Neurohacker Collective"[Affiliation] OR ("Elysium"[All Fields] AND (pterostilbene[tiab] OR "nicotinamide riboside"[tiab])) OR EH301[tiab])'),
    "pubmed_adult_trial": ('pm', TERM + ' AND ("Clinical Trial"[pt] OR crossover[tiab] OR placebo[tiab] OR randomized[tiab] OR "open-label"[tiab]) AND (NAD[tiab] OR fatigue[tiab] OR strength[tiab] OR walking[tiab] OR exercise[tiab] OR recovery[tiab])'),
    "registry_product": ('reg', '"Qualia NAD" OR "Neurohacker Collective" OR "Elysium Basis" OR EH301 OR NRPT OR (nicotinamide riboside AND pterostilbene)'),
    "registry_nr": ('reg', '"nicotinamide riboside" OR NIAGEN OR EH301'),
}
PUBLIC = {
    "qualia-retail": "https://www.qualialife.com/shop/qualia-nad",
    "basis-label": "https://www.elysiumhealth.com/pages/basis-supplement-facts",
    "qualia-march": "https://api.biorxiv.org/details/medrxiv/10.1101/2025.03.19.25324259",
    "qualia-may": "https://api.biorxiv.org/details/medrxiv/10.1101/2025.05.14.25327611",
}


def capture():
    CACHE.mkdir(parents=True, exist_ok=True)
    receipts = {}
    for label, url in {**{n: source.REGISTRY + "/" + n for n in
                          ["NCT06812416", "NCT06505967", "NCT07132801", "NCT03635411"]}, **PUBLIC}.items():
        try:
            raw, receipt = source.fetch(url)
            path = CACHE / (label + ".raw")
            path.write_bytes(raw)
            assert sha256(path.read_bytes()).hexdigest() == receipt["sha256"]
            immutable = CACHE / "sha256" / receipt["sha256"]
            immutable.parent.mkdir(exist_ok=True)
            if not immutable.exists():
                immutable.write_bytes(raw)
            receipts[label] = {**receipt, "localPath": str(path.relative_to(BKS).as_posix())}
            receipts[label]["contentAddressedPath"] = immutable.relative_to(BKS).as_posix()
            if label.startswith("NCT"):
                data = json.loads(raw)
                projected = source.project(data)
                projected["designNotes"] = data["protocolSection"].get("descriptionModule", {})
                receipts[label]["projection"] = {k:projected[k] for k in
                    ("nct","title","status","lastUpdate","enrollment","design","hasResults","arms","interventions","primary","secondary","designNotes")}
            elif "medrxiv" in url:
                receipts[label]["versions"] = [{k:v for k,v in p.items() if k in ("title","version","date","published","jatsxml","doi")} for p in json.loads(raw)["collection"]]
        except (OSError, ValueError, KeyError) as exc:
            receipts[label] = {"url":url,"error":str(exc)[:360]}
        save(HERE / "source-receipts.json", receipts)
    search = {}
    for label, (kind, query) in QUERIES.items():
        pages = []
        token = None
        while True:
            if kind == "pm":
                page = source.pubmed_find(query, 100, token or 0)
                token = page["nextOffset"]
            else:
                page = source.trials_find(query, 100, token, field="intervention")
                token = page["nextToken"]
            pages.append(page)
            if token is None:
                break
            time.sleep(.4)
        search[label] = {"query":query,"field":"PubMed field tags" if kind == "pm" else "query.intr","pages":pages}
        save(HERE / "search.json", search)
        time.sleep(.4)
    ids = list(dict.fromkeys(i for name, q in search.items() if name.startswith("pubmed") for p in q["pages"] for i in p["pmids"]))
    batches = []
    for start in range(0,len(ids),40):
        batch = source.pubmed_get(ids[start:start+40])
        batches.append(batch)
        time.sleep(.4)
    save(CACHE / "pubmed-batches.json", batches)
    save(HERE / "pubmed-receipts.json", [{"source":b["source"],"missing":b["missing"],"pmids":[r["pmid"] for r in b["records"]]} for b in batches])


if __name__ == "__main__":
    capture()
