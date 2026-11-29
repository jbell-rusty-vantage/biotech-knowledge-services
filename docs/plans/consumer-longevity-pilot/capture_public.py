"""Capture selected public sources into the local pilot evidence store. No auth or model calls."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import unicodedata
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
import pymupdf

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / ".scratch/consumer-longevity-pilot/public"
SOURCES = {
    "qualia": "https://www.qualialife.com/shop/qualia-senolytic",
    "qualia-shop": "https://www.qualialife.com/shop",
    "timeline": "https://www.timeline.com/products/mitopure-softgels-vegan",
    "patent": "https://patents.google.com/patent/US11969408B2/en",
    "niagen-shop": "https://www.truniagen.com/products.json?limit=250",
    "elysium-shop": "https://www.elysiumhealth.com/products.json?limit=250",
    "basis": "https://www.elysiumhealth.com/pages/basis-supplement-facts",
    "truage": "https://www.trudiagnostic.com/about-truage",
    "trucase": "https://www.trudiagnostic.com/case-studies-sub-page-1",
    "systemage": "https://www.generationlab.com/the-systemage-test",
    "system-science": "https://www.generationlab.com/science",
    "niagen-history": "https://investors.niagenbioscience.com/news/news-details/2025/ChromaDex-Corp--Announces-Name-Change-to-Niagen-Bioscience-Inc--and-New-Ticker-Symbol-NAGE-Effective-March-19-2025/default.aspx",
    "inside-study-pdf": "https://www.nature.com/articles/s41598-018-33008-7.pdf",
    "insidetracker": "https://www.insidetracker.com/plans",
    "inside-blood": "https://info.insidetracker.com/blood-test",
    "inside-panel": "https://support.insidetracker.com/en-US/ultimate-panel-288948",
    "qualia-paper": "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13207486/fullTextXML",
    "qualia-methods": "https://mdpi-res.com/d_attachment/ijms/ijms-27-04406/article_deploy/ijms-27-04406.pdf",
    "nr-case": "https://www.diva-portal.org/smash/get/diva2%3A1546716/FULLTEXT01.pdf",
    "glycanage": "https://glycanage.com/personal-report-female.pdf",
    "glycan-shop": "https://glycanage.com/",
    **{f"label-{n}": f"https://api.ods.od.nih.gov/dsld/v9/label/{n}" for n in [320866,325596,323170]},
    **{f"abstract-{n}": f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A{n}%20AND%20SRC%3AMED&resultType=core&format=json" for n in
       [42196384,35050355,35584623,31278280,29184669,35998039,30279436,33049709,24325898,37927483]},
}

def capture(item):
    key, url = item
    directory = OUT / key
    directory.mkdir(exist_ok=True, parents=True)
    manifest = directory / "manifest.json"
    if manifest.exists():
        return key, "cached"
    try:
        r = requests.get(url, timeout=35, headers={"User-Agent":"BellLabs consumer evidence research/1.0"})
        r.raise_for_status()
        raw = r.content
        links = []
        if raw.startswith(b"%PDF"):
            with pymupdf.open(stream=raw, filetype="pdf") as pdf:
                body = "\f".join(page.get_text() for page in pdf)
            parser = "PyMuPDF " + pymupdf.VersionBind
        elif raw.lstrip().startswith((b"{",b"[")):
            body = json.dumps(r.json(), ensure_ascii=False, indent=2)
            parser = "Python JSON indent=2"
        else:
            doc = BeautifulSoup(raw, "html.parser")
            for el in doc(["script","style","noscript"]):
                el.decompose()
            links = [(a.get_text(" ", strip=True), urljoin(r.url, a["href"])) for a in doc.select("a[href]")]
            body = "\n".join(doc.stripped_strings)
            parser = "BeautifulSoup html.parser stripped_strings LF"
        body = unicodedata.normalize("NFC",body).replace("\r\n","\n")
        (directory / "source.bin").write_bytes(raw)
        (directory / "text.txt").write_bytes(body.encode())
        (directory / "links.json").write_text(json.dumps(links, ensure_ascii=False), encoding="utf8")
        if "Cookies must be enabled" in body[:400] or "checking your browser" in body[:400].lower():
            raise ValueError("Browser challenge, no evidence captured")
        record = {"id":key,"url":url,"resolved":r.url,"at":datetime.now(timezone.utc).isoformat(),
                  "bytes":len(raw),"sourceSha256":sha256(raw).hexdigest(),
                  "textSha256":sha256(body.encode()).hexdigest(),"parser":parser}
        manifest.write_text(json.dumps(record,indent=2),encoding="utf8")
        return key, f"{len(raw)} bytes"
    except (requests.RequestException,ValueError) as ex:
        return key, str(ex)[:170]

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(capture,SOURCES.items()):
            print(*result,flush=True)
