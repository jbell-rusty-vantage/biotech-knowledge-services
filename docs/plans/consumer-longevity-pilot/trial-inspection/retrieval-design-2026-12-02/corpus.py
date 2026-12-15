"""Build a read-only, source-addressable trial corpus from pinned local captures."""
from dataclasses import asdict, dataclass
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
FAMILIES = {"J": "NCT03754842", "D": "NCT02678611", "Q": "NCT06505967"}
RELEASE = "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
# The hash pins select the captured bytes even when another inventory appears later.
PINS = {
    "J.article": "b76c977301a54044b9e79ffabdba50fc2581947f79a55a6a85227a7352176fb0",
    "D.article": "2da8b6a38234843b95d15e9ec6214a19914ee9cdad1c90742bd66636a8626233",
    "D.table3": "8aede7e10c9a69073903fd8a941d31ab445f3625c6c6ddac0f0a07cbb00c6025",
    "NCT06505967": "23edc31f58ab64ec53c424936e9926a6f71c6195e318bf841fcd983495cb3ef9",
    "qualia-retail": "d46505e1176e2f9b8c744cd5999c5faa48fa9a6d1e7b2bb7bc41578afd30f40b",
    "basis-label": "32dbc34d5f84bdac2717a9f4e8756ed567990fdd06c00643a5eae76fcef121df",
    "qualia-march": "8fd61c92f65499a05f008e5ce2a904494942f0f3063759f8aff8fc074a23864e",
    "qualia-may": "596bcb413b7e9d197f1d0803bc4faa11523f123013284ff5caaeef70be5ec00e",
}


@dataclass(frozen=True)
class Hit:
    key: str
    family: str
    source: str
    locator: dict
    url: str
    breadcrumb: str
    text: str
    role: str

    def view(self):
        result = asdict(self)
        result.update(snapshot=PINS[self.source], familyId=FAMILIES.get(self.family, self.family))
        result["textSha256"] = sha256(self.text.encode()).hexdigest()
        return result


def compact(text):
    return " ".join(text.split())


def content(node):
    return compact("".join(node.itertext())) if node is not None else ""


def verified(artifact, path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != PINS[artifact]:
        raise ValueError(f"Stale capture for {artifact}. Existing locators require re-anchoring.")
    return raw


def load_trial(family, name):
    artifact = family + "." + name
    captures = ROOT / ".scratch/trial-inspection"
    for manifest in sorted(captures.glob(FAMILIES[family] + "-*/inventory.json")):
        record = json.loads(manifest.read_bytes())["assets"].get(name, {})
        if record.get("sha256") == PINS[artifact]:
            return verified(artifact, manifest.parent / record["file"]), record["url"]
    raise FileNotFoundError(f"Pinned original missing: {artifact}")


def article_hits(family, pmc):
    raw, _ = load_trial(family, "article")
    root = ET.fromstring(raw)
    artifact = family + ".article"
    def hit(key, loc, breadcrumb, text, role, anchor):
        return Hit(family + ":" + key, family, artifact, loc,
                   f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/#{anchor}", breadcrumb, text, role)
    for section in root.findall(".//body//sec"):
        section_id = section.get("id")
        if not section_id:
            continue
        title = content(section.find("title"))
        for number, para in enumerate(section.findall("p"), 1):
            yield hit(f"{section_id}/p{number}",
                      {"jatsId": section_id, "child": "p", "ordinal": number},
                      title, content(para), "author_passage", section_id)
    for figure in root.iter("fig"):
        fid = figure.get("id")
        caption = content(figure.find("caption"))
        title = content(figure.find("caption/title")) or content(figure.find("label"))
        yield hit(fid, {"jatsId": fid, "child": "caption"}, title, caption, "figure_caption", fid)
        # Some captions group subpanels in one sentence. Always let readers open the entire caption.
        markers = list(re.finditer(r"\(([A-F])\)", caption))
        for i, m in enumerate(markers):
            end = markers[i+1].start() if i+1 < len(markers) else len(caption)
            panel = m[1]
            yield hit(f"{fid}/{panel}", {"jatsId": fid, "child": "caption", "panel": panel,
                                        "normalizedCaptionOffsets": [m.start(), end]},
                      title + " panel " + panel, caption[m.start():end], "panel_marker", fid)
    for ref in root.iter("ref"):
        rid = ref.get("id")
        if rid:
            yield hit(rid, {"jatsId": rid}, "References", content(ref), "bibliography", rid)


def table_hits():
    raw, url = load_trial("D", "table3")
    with ZipFile(BytesIO(raw)) as doc:
        body = ET.fromstring(doc.read("word/document.xml")).find(WORD+"body")
    table = body.find(WORD+"tbl")
    rows = [[compact("".join(t.text or "" for t in c.iter(WORD+"t")))
             for c in r.findall(WORD+"tc")] for r in table.findall(WORD+"tr")]
    notes = [content(p) for p in body.findall(WORD+"p") if content(p)]
    for row_num, row in enumerate(rows[3:], 4):
        for col in range(1, 4):
            loc = {"member": "word/document.xml", "table": 1, "row": row_num, "column": col+1,
                   "header": rows[0][col], "statistic": rows[1][col], "variable": rows[2][0],
                   "rowLabel": row[0], "notes": notes}
            yield Hit(f"D:S3/r{row_num}c{col+1}", "D", "D.table3", loc, url,
                      "Supplementary Table 3 / "+row[0]+" / "+rows[0][col], row[col], "aggregate_cell")


def other_hits():
    receipt_file = HERE.parents[1]/"first-screen/2026-12-02-oral-nr/source-receipts.json"
    receipts = json.loads(receipt_file.read_bytes())
    def get(key):
        rec = receipts[key]
        path = (ROOT/rec["contentAddressedPath"]).with_name(PINS[key])
        return verified(key, path), rec["url"]
    key = FAMILIES["Q"]
    raw, url = get(key)
    reg = json.loads(raw)
    ps = reg["protocolSection"]
    if ps["identificationModule"]["nctId"] != key:
        raise ValueError("Wrong registry record")
    for kind, module, item, role in (
            ("primary", "outcomesModule", "primaryOutcomes", "planned_endpoint"),
            ("intervention", "armsInterventionsModule", "interventions", "registered_intervention")):
        for i, entry in enumerate(ps[module][item]):
            yield Hit(f"Q:{kind}/{i}", "Q", key, {"jsonPointer": f"/protocolSection/{module}/{item}/{i}"},
                      url, f"Qualia NAD+ registry / {item}", json.dumps(entry, ensure_ascii=False), role)
    yield Hit("Q:results", "Q", key, {"jsonPointer": "/hasResults"}, url, "Registry / posted results",
              json.dumps(reg["hasResults"]), "posting_status")
    for label_key, family, phrase, suffix in (
        ("qualia-retail", "label:qualia", "300 mg", "Qualia NAD+"),
        ("basis-label", "label:basis", "NR (Nicotinamide Riboside Chloride) 250 mg", "Basis")):
        raw, url = get(label_key)
        marker = phrase.encode()
        if raw.count(marker) != 1:
            raise ValueError("Label text ambiguous or absent " + label_key)
        at = raw.index(marker)
        if label_key == "qualia-retail":
            start, end = raw.rindex(b"<tr>", 0, at), raw.index(b"</tr>", at)+5
            visible = compact(re.sub("<[^>]*>", " ", raw[start:end].decode()))
        else:
            start = raw.rindex(b">", 0, at)+1
            end = raw.index(b"</td>", at)
            visible = compact(raw[start:end].decode())
        yield Hit(label_key, family, label_key, {"byteOffsets": [start, end]}, url,
                  f"{suffix} / supplement facts / NR", visible, "retail_label")
    for code, latest, expected in (("march", "4", "NCT06812416"), ("may", "3", key)):
        artifact = "qualia-"+code
        raw, url = get(artifact)
        docs = json.loads(raw)["collection"]
        for i, doc in enumerate(docs):
            if str(doc["version"]) != latest:
                continue
            field = doc["abstract"]
            ids = set(re.findall(r"NCT\d{8}", field))
            if ids != {expected}:
                raise ValueError(f"Conflicting reported trial IDs: {ids}")
            at = field.index(expected)
            yield Hit(f"{artifact}/v{latest}", ("Q" if expected == key else expected), artifact,
                      {"jsonPointer": f"/collection/{i}/abstract", "textOffsets": [at, at+len(expected)]},
                      url, doc["title"]+f" / preprint version {latest}", expected, "reported_trial_id")


def corpus():
    if json.loads((ROOT/"schema/pinned/PIN.json").read_bytes())["schemaReleaseDigest"] != RELEASE:
        raise ValueError("Schema pin changed. Review the fixture before replaying.")
    items = [*article_hits("J", "PMC9675477"), *article_hits("D", "PMC5701244"),
             *table_hits(), *other_hits()]
    by_key = {h.key: h for h in items}
    if len(by_key) != len(items):
        raise ValueError("Duplicate source selectors")
    return by_key

