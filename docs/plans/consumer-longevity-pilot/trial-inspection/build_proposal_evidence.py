"""Rebuild the review preview from two public XML snapshots and the deposited JPEG."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import xml.etree.ElementTree as ET

from inspect_trial import HERE, article_index, content

DEST = HERE / "proposal"
REPO = HERE.parents[3]
FIGURE_HASH = "23d6164768a02651b9386a1bc67a9b4e2e464d0ed1dfcc86f102aeb7ac94c3bd"
# These decisions describe the relevance of a record for the accepted question.
ROUTES = {
    "Candidate human intervention": {7, 9, 20, 21, 24, 32, 33, 34, 35, 36, 38, 43},
    "Human background": {1, 5, 22, 27, 28},
    "Mechanistic context": {6, 10, 11, 12, 13, 14, 15, 16, 17, 18, 25, 26, 29, 30, 31, 41},
    "Review": {3, 4, 8, 19},
    "Methods or software": {23, 39, 40, 42},
    "Correction": {2, 37},
}
NOTES = {
    1: "Muscle mass and survival are observational background for choosing a target.",
    2: "Resolve the corrected consensus document before citing its diagnostic definition.",
    7: "PubMed indexes Clinical Trial. Inspect the measurement design before assigning intervention eligibility.",
    9: "Exercise-training context. Verify groups and tissue measures.",
    17: "Mouse intervention motivates the stem-cell hypothesis. Preserve species and intervention.",
    20: "Verify the EH301 formulation and exposure. ALS and functional decline differ from an acute injury model.",
    21: "Previously resolved to NCT02678611. Reuse the study identity. Its blood biomarker and uninjured mobility assessments have separate scopes.",
    24: "Relevant experimental injury and recovery in older men. Check cohort independence, training and comparator.",
    30: "Human donor cells and in vivo experiments. Preserve experimental system per result.",
    32: "NR-only candidate for blood biomarker context.",
    33: "NR-only candidate for muscle metabolomics. Check compound, period and crossover dependence.",
    34: "Different exposure, population and outcome. Inspect the full report for its applicable subquestion.",
    35: "NR-only and exercise metabolism. Screen even with no RCT publication tag.",
    36: "Resolve registration and cohort overlap before counting related reports.",
    37: "Resolve the original niacin study and read the correction together. Count an original cohort once.",
    38: "Human injury-model comparison. The intervention tests injury induction.",
    40: "Histology-analysis software. Link as a methods dependency.",
    41: "Intravenous dosing in mice. Keep species and route attached to the result.",
    42: "Mass-spectrometry software. Preserve the cited tool version and its analytical role.",
    43: "Human ibuprofen comparison used in Jensen’s power calculation. Follow the measurement assumptions.",
}
DEFAULTS = {
    "Human background": "Screen population, study design and relevance as contextual human evidence.",
    "Mechanistic context": "Review experimental system and exposure for mechanistic relevance.",
    "Review": "Trace pertinent claims back to their original reports.",
    "Methods or software": "Follow the method or assay that Jensen used.",
}
TYPES = """Study RegistrationVersion Publication StudyPopulation StudyArm InterventionComponent
OutcomeDefinition StudyResult Product ProductVariant Package LabelVersion IngredientMaterial
ChemicalSubstance Person Organization Award AssayVersion Biomarker Metric Target
Source SourceSnapshot SourceLocator Chunk CaptureAttempt DataAssetVersion AlgorithmVersion
Claim Assertion Assessment Adjudication Activity Report ReportItem""".split()


def build(article, pubmed, figure, pasted):
    root = ET.parse(article).getroot()
    index = article_index(root)
    assert index["ids"]["pmcid"] == "PMC9675477"
    records = {c.findtext("PMID"): c for c in ET.parse(pubmed).findall(".//MedlineCitation")}
    parents = {c: p for p in root.iter() for c in p}
    paragraphs = root.findall("./body//p")
    rows = []
    for n, ref in enumerate(index["references"], 1):
        pmid = ref["identifiers"]["pmid"]
        record = records[pmid]
        route, = [k for k, values in ROUTES.items() if n in values]
        mentions = []
        for m in index["citationMentions"]:
            if ref["id"] in m["targets"]:
                ancestor = paragraphs[m["paragraph"] - 1]
                while ancestor.tag not in {"sec", "body"}:
                    ancestor = parents[ancestor]
                mentions.append({"section": content(ancestor.find("title")), "p": m["paragraph"],
                                 "basis": m.get("basis", "explicit")})
        rows.append({"n": n, "title": content(record.find("Article/ArticleTitle")), "pmid": pmid,
                     "author": record.findtext("Article/AuthorList/Author/LastName") or "",
                     "doi": ref["identifiers"].get("doi"), "types": [t.text for t in record.findall("Article/PublicationTypeList/PublicationType")],
                     "corrections": [c.findtext("PMID") for c in record.findall(".//CommentsCorrections[@RefType='ErratumFor']")],
                     "route": route, "note": NOTES.get(n, DEFAULTS.get(route)), "mentions": mentions})
    if len(rows) != 43 or len(records) != 43 or not all(r["note"] and r["mentions"] for r in rows):
        raise ValueError("Reference coverage differs from the reviewed paper")
    if pasted:
        pmids = re.findall(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", pasted.read_text(encoding="utf-8-sig"))
        if pmids != [r["pmid"] for r in rows]:
            raise ValueError("Pasted references differ in membership or order")
    if sha256(figure.read_bytes()).hexdigest() != FIGURE_HASH:
        raise ValueError("The deposited figure changed. Review panel locators first.")
    cards = {}
    for name in TYPES:
        sdl = (REPO / "workspace" / "sdl" / (name + ".graphql")).read_text(encoding="utf8")
        cards[name] = re.findall(r"^  (\w+):\s*([\w!\[\]]+)", sdl, re.M)
    snapshot_hashes = {key: sha256(path.read_bytes()).hexdigest()
                       for key, path in [("article", article), ("pubmed", pubmed), ("figure", figure)]}
    payload = {"references": rows, "cards": cards, "sourceHashes": snapshot_hashes,
               "pin": json.loads((REPO / "schema/pinned/PIN.json").read_text())["schemaReleaseDigest"]}
    (DEST / "evidence.js").write_text("const evidence = " + json.dumps(payload, ensure_ascii=False, indent=1) + ";\n", encoding="utf8")
    shutil.copyfile(figure, DEST / "jensen-figure-4.jpg")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("article", "pubmed", "figure"):
        parser.add_argument("--" + option, required=True, type=Path)
    parser.add_argument("--pasted", type=Path)
    build(**vars(parser.parse_args()))
