"""Fetch additional public catalogs and diagnostic methods sources used for the dossier census."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
from urllib.parse import urlencode
from urllib.parse import urljoin
from bs4 import BeautifulSoup
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from capture_public import capture, OUT

sources = {
    "inside-panel":"https://support.insidetracker.com/en-US/ultimate-panel-288948",
    "inside-ultimate":"https://store.insidetracker.com/products/ultimate",
    "inside-shop":"https://store.insidetracker.com/products.json?limit=250",
    "inside-storefront":"https://store.insidetracker.com/",
    "tru-shop":"https://shop.trudiagnostic.com/products.json?limit=250",
    "tru-storefront":"https://shop.trudiagnostic.com/collections/shopfront",
    "glycan-plans":"https://glycanage.com/glycanage-test",
    "glycan-all":"https://glycanage.com/shop",
    "timeline-shop":"https://www.timeline.com/shop",
    "timeline-bundles":"https://www.timeline.com/shop/mitopurebundles",
    "timeline-samples":"https://www.timeline.com/shop/samples",
    "timeline-accessories":"https://www.timeline.com/shop/bundles",
    "timeline-skincare":"https://www.timeline.com/skincare",
    "system-faq":"https://www.generationlab.com/FAQs",
    "system-biomarkers":"https://www.generationlab.com/biomarkers",
    "inside-shop-page2":"https://store.insidetracker.com/products.json?limit=250&page=2",
    "timeline-skin-all":"https://www.timeline.com/skincare/shop",
    "glyco-dia":"https://glycanage.com/glycodiarisk",
    "qualia-bundles":"https://www.qualialife.com/bundles",
    "qualia-company":"https://www.qualialife.com/faqs/company-manufacturing/category_index",
    "abstract-24325898":"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A24325898%20AND%20SRC%3AMED&resultType=core&format=json",
}
case_terms = {
    "qualia": '"Qualia Senolytic" OR "Neurohacker Collective"',
    "timeline": '"Mitopure" OR "urolithin A"',
    "niagen": '"Tru Niagen" OR "nicotinamide riboside"',
    "elysium": '"Elysium Health" OR (pterostilbene AND "nicotinamide riboside")',
    "trudiagnostic": '"TruDiagnostic" OR "TruAge" OR "OMICmAge"',
    "generation-lab": '"Generation Lab" OR "SystemAge"',
    "insidetracker": '"InsideTracker" OR "Segterra"',
    "glycanage": '"GlycanAge" OR "glycan age"',
}
for slug, names in case_terms.items():
    query = f'({names}) AND (PUB_TYPE:"Case Reports" OR TITLE:"case report" OR TITLE:"case series")'
    sources[f"cases-{slug}"] = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urlencode(
        {"query":query, "format":"json", "pageSize":25, "resultType":"core"})
if __name__=="__main__":
    with ThreadPoolExecutor(max_workers=4) as pool:
        for item in pool.map(capture,sources.items()):
            print(*item, flush=True)
    page = BeautifulSoup((OUT/"system-biomarkers/source.bin").read_bytes(),"html.parser")
    assets = [tag["src"] for tag in page.select("script[src]") if "/biomarkers/page" in tag["src"]]
    for i, src in enumerate(assets):
        print(*capture((f"system-display-{i}", urljoin(sources["system-biomarkers"],src))))
