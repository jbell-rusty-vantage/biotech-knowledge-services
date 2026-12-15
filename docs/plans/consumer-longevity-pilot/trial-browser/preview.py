"""Materialize a review-only projection in the dedicated local Neo4j Browser."""
import argparse
import base64
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.request import ProxyHandler, Request, build_opener

HERE = Path(__file__).resolve().parent
PILOT = HERE.parent
AUTH = PILOT.parents[2] / ".scratch/trial-browser/neo4j-auth.txt"
ENDPOINT = "http://127.0.0.1:7491/db/neo4j/tx/commit"
QUEUE = PILOT / "first-screen/2026-12-02-oral-nr/queue.json"


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def transaction(statements):
    user, password = AUTH.read_text().strip().split("/", 1)
    token = base64.b64encode(f"{user}:{password}".encode()).decode()
    request = Request(ENDPOINT, data=json.dumps({"statements": statements}).encode(),
                      headers={"Content-Type": "application/json", "Authorization": f"Basic {token}"})
    # Keep the local-only credential on loopback even if host proxies are configured.
    with build_opener(ProxyHandler({})).open(request, timeout=25) as response:
        result = json.load(response)
    if result["errors"]:
        raise RuntimeError(result["errors"])
    return result["results"]


class Projection:
    def __init__(self):
        self.nodes = defaultdict(dict)
        self.edges = defaultdict(set)

    def node(self, label, key, name, **props):
        self.nodes[label][key] = {"id": key, "name": name, **props}
        return key

    def link(self, start, relation, end):
        self.edges[relation].add((start, end))

    def statements(self):
        statements = []
        for label, entries in self.nodes.items():
            statements.append({"statement": f"UNWIND $rows AS row MERGE (n:ReviewNode {{id: row.id}}) "
                               f"SET n:{label}, n += row RETURN count(n) AS processed",
                               "parameters": {"rows": list(entries.values())}})
        for rel, pairs in self.edges.items():
            statements.append({"statement": "UNWIND $rows AS row MATCH (a:ReviewNode {id: row[0]}), "
                               f"(b:ReviewNode {{id: row[1]}}) MERGE (a)-[r:{rel}]->(b) RETURN count(r) AS processed",
                               "parameters": {"rows": sorted(pairs)}})
        return statements


def add_source(graph, family, key, url, label):
    source = graph.node("ReviewSource", key, label, url=url)
    graph.link(family, "HAS_SOURCE", source)
    return source


def add_roster(graph):
    prior = graph.node("ReviewScreen", "screen:injury", "Earlier injury-focused screen")
    for row in read(PILOT / "first-screen/roster.json"):
        pmid = row["pmid"]
        family = graph.node("ReviewFamily", "pmid:" + pmid, f"PMID {pmid}", pmid=pmid,
                            nct=row["nct"], priorRole=row["role"], population=row["population"],
                            intervention=row["intervention"], outcomes=row["outcomes"], nextCheck=row["nextCheck"])
        graph.link(prior, "SCREENED", family)
        add_source(graph, family, "pubmed:" + pmid, f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", "PubMed " + pmid)
        if row["nct"]:
            nct = row["nct"]
            add_source(graph, family, "registry:" + nct, f"https://clinicaltrials.gov/study/{nct}", nct)


def add_fixtures(graph):
    reading = graph.node("ReviewScreen", "fixtures:oral-nr", "Oral NR product and trial reading")
    basis = graph.node("ReviewProduct", "product:basis", "Elysium Basis")
    qualia = graph.node("ReviewProduct", "product:qualia", "Qualia NAD+")
    for product in (basis, qualia):
        graph.link(reading, "REVIEWS_PRODUCT", product)
    qualia_reg = graph.node("ReviewSource", "registry:NCT06505967", "Qualia registry lead",
                            url="https://clinicaltrials.gov/study/NCT06505967")
    graph.link(qualia, "HAS_STUDY_LEAD", qualia_reg)

    fixtures = [
        ("35998039", "Jensen", "9675477", "Dose and product edition require comparison",
         [("F3", "Figure 3A", "Whole-blood NAD+"), ("F3", "Figure 3B", "Muscle NAD+"),
          ("F4", "Figure 4D", "Post-injury knee-extension strength")]),
        ("29184669", "Dellinger", "5701244", "Check each randomized arm against the retail serving",
         [("Tab1", "Table 1", "Adverse events"), ("Fig2", "Figure 2", "Whole-blood NAD+")])]
    for pmid, name, pmc, match, panels in fixtures:
        family = "pmid:" + pmid
        graph.nodes["ReviewFamily"][family].update(name=name, productCheck=match)
        graph.link(basis, "HAS_STUDY_LEAD", family)
        article_url = f"https://pmc.ncbi.nlm.nih.gov/articles/PMC{pmc}/"
        paper = add_source(graph, family, f"pmc:{pmc}", article_url, name + " original report")
        for anchor, panel, measure in panels:
            loc = graph.node("ReviewLocator", f"pmc:{pmc}:{panel}", panel, resolvesTo=anchor,
                             url=article_url + "#" + anchor, measure=measure)
            graph.link(paper, "HAS_LOCATOR", loc)

    packet = read(PILOT / "trial-inspection/proposal/jensen-packet.json")
    for row in packet["results"]:
        finding = graph.node("ReviewFinding", "jensen:" + row["id"], row["direction"],
                             contrast=row["contrast"], uncertainty=row["uncertainty"], time=row["window"],
                             provenance="Jensen worked review packet", origin=row["origin"])
        graph.link("pmid:35998039", "HAS_WORKED_FINDING", finding)
        for loc in packet["locators"]:
            if loc["id"] == "strength-panel" and loc["id"] in row["locatorIds"]:
                graph.link(finding, "LOCATED_AT", "pmc:9675477:Figure 4D")


def add_queue(graph):
    screen = graph.node("ReviewScreen", "screen:2026-12-02:oral-nr", "Adult oral NR inclusion review")
    for row in read(QUEUE)["families"]:
        key = row["familyId"]
        props = {k: v for k, v in row.items() if k in {"pmid", "nct", "productMatch", "priorRole",
                 "proposedRole", "recommendation", "ownerStatus", "sourceUrl", "population", "intervention",
                 "finding", "issue", "sourceClass", "rank", "depth"} and isinstance(v, (str, int))}
        existing = graph.nodes["ReviewFamily"].get(key, {})
        graph.node("ReviewFamily", key, existing.get("name", row["title"]),
                   **{**{k: v for k, v in existing.items() if k not in {"name", "id"}}, **props, "title": row["title"]})
        graph.link(screen, "QUEUES", key)
        if key in {"nct:NCT06812416", "nct:NCT06505967", "nct:NCT07132801"}:
            graph.link("product:qualia", "HAS_STUDY_LEAD", key)
        if row.get("sourceUrl"):
            add_source(graph, key, "url:" + row["sourceUrl"], row["sourceUrl"], "Review source")
        if row.get("nct") and re.fullmatch(r"NCT\d{8}", row["nct"]):
            nct = row["nct"]
            add_source(graph, key, "registry:" + nct, f"https://clinicaltrials.gov/study/{nct}", nct)


def add_inspection(graph):
    folder = PILOT / "trial-inspection/graph-design-2026-12-02"
    inspection = read(folder / "jensen.json")
    citations = read(folder / inspection["referenceLedger"])
    paper = "pmc:9675477"
    family = "pmid:35998039"
    for ref in citations["entries"]:
        entry = graph.node("ReviewReference", f"{paper}:{ref['entry']}", ref["entry"] + " " + ref["title"],
                           entry=ref["entry"], role=ref["classification"], note=ref["screeningNote"],
                           sourcePath=ref["sourcePath"], snapshot=citations["citingSnapshot"])
        graph.link(paper, "HAS_REFERENCE", entry)
        if ref["pmid"]:
            pmid = ref["pmid"]
            target = graph.node("ReviewSource", "pubmed:" + pmid, "PubMed " + pmid,
                                url=f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")
            graph.link(entry, "CITES_WORK", target)
        for occ in ref["occurrences"]:
            location = graph.node("ReviewOccurrence", "xref:" + occ["id"], occ["basis"] + " citation",
                                  path=occ["path"], endPath=occ["endPath"], paragraph=occ["paragraph"])
            graph.link(entry, "CITED_AT", location)
    for result in inspection["results"]:
        panel = "Figure " + result["figurePanel"]
        anchor = "F" + result["figurePanel"][:-1]
        loc = f"{paper}:{panel}"
        if loc not in graph.nodes["ReviewLocator"]:
            graph.node("ReviewLocator", loc, panel, resolvesTo=anchor, measure=result["measure"],
                       url=f"https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/#{anchor}")
            graph.link(paper, "HAS_LOCATOR", loc)
        finding_id = "jensen:functional-finding" if result["id"] == "strength" else "jensen:" + result["id"]
        finding = graph.nodes["ReviewFinding"].setdefault(finding_id, {"id": finding_id})
        finding.update(name=result["authorsFinding"], contrast=result["contrast"], measure=result["measure"],
                       cohort=result["cohort"], sourceSnapshot=citations["citingSnapshot"])
        graph.link(family, "HAS_WORKED_FINDING", finding_id)
        graph.link(finding_id, "LOCATED_AT", loc)
    for arm in inspection["arms"]:
        arm_id = graph.node("ReviewArm", f"{family}:{arm['id']}", arm["label"])
        graph.link(family, "HAS_ARM", arm_id)
        for item in arm["components"]:
            material = item["verbatim"]
            comp = graph.node("ReviewArmComponent", f"{arm_id}:{material}", material, **item)
            graph.link(arm_id, "ADMINISTERED", comp)
    companion = graph.node("ReviewSource", "pmc:12141666", "Companion report",
                           url="https://pmc.ncbi.nlm.nih.gov/articles/PMC12141666/")
    graph.link(family, "HAS_PARTIAL_COHORT_REUSE_REPORT", companion)
    for lead in inspection["datasets"]:
        dataset = graph.node("ReviewDatasetLead", "dataset:" + lead["id"], lead["id"], role=lead["role"],
                             url=lead["uri"], access=lead["access"], filesVerified=lead["filesVerified"])
        graph.link(companion, "MENTIONS_DATASET", dataset)


def add_reader_examples(graph):
    folder = PILOT / "trial-inspection/retrieval-design-2026-12-02"
    products = {"Qualia NAD+": "product:qualia", "Elysium Basis": "product:basis"}
    for case in read(folder / "read-examples.json"):
        entry = case["entry"]
        title = entry.get("question") or entry.get("measurement") or " ".join(entry.values())
        case_id = graph.node("ReviewQuestion", "question:" + title, title, status=case["status"],
                             answer=case["answer"], productMatch=case.get("productMatch"))
        if entry.get("product") in products:
            graph.link(products[entry["product"]], "HAS_READER_QUESTION", case_id)
        for hit in case["evidence"]:
            witness = graph.node("ReviewPassage", "passage:" + hit["key"], hit["breadcrumb"],
                                 excerpt=hit["text"], role=hit["role"], url=hit["url"],
                                 snapshot=hit["snapshot"], locator=json.dumps(hit["locator"], ensure_ascii=False),
                                 family=hit["familyId"])
            graph.link(case_id, "INSPECTS", witness)
            if hit["familyId"].startswith("NCT"):
                registry = "registry:" + hit["familyId"]
                if registry in graph.nodes["ReviewSource"]:
                    graph.link(witness, "IN_REGISTERED_FAMILY", registry)


def add_followup(graph):
    review = graph.node("ReviewScreen", "followup:oral-nr:2026-12-02", "Independent follow-up on eight search records")
    for row in read(QUEUE.parent / "frontier-review/triage.json"):
        key = graph.node("ReviewFollowup", "followup:" + row["id"], row["title"], disposition=row["disposition"],
                         sourceIds=row["screenIds"], scope=row["scope"], sources=row["urls"])
        graph.link(review, "TRIAGED", key)
        if row["queueId"]:
            graph.link(key, "RESOLVES_TO", row["queueId"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", action="store_true", help="include the dated broader review queue")
    parser.add_argument("--verify", action="store_true", help="read back the dated projection and published queries")
    args = parser.parse_args()
    if args.verify:
        samples = [q.strip() for q in (HERE / "queries.cypher").read_text(encoding="utf-8").split(";") if q.strip()]
        sizes = [len(res["data"]) for res in transaction([{"statement": q} for q in samples])]
        expected_prefix = [6, 5, 25, len(read(QUEUE)["families"]), 13]
        # B23 may occur in several places. One cited work plus at least one occurrence must resolve.
        if sizes[:5] != expected_prefix or len(sizes) != 7 or sizes[5] < 2 or sizes[6] != 7:
            raise RuntimeError(f"Unexpected starter query row counts: {sizes}")
        stats = transaction([{"statement": "MATCH (n:ReviewNode) RETURN count(n)"},
                             {"statement": "MATCH (:ReviewNode)-[r]->(:ReviewNode) RETURN count(r)"},
                             {"statement": "MATCH (s:ReviewScreen {id:'screen:2026-12-02:oral-nr'})"
                                           "-[:QUEUES]->(f) RETURN f.ownerStatus, count(f) ORDER BY f.ownerStatus"}])
        fields = ("familyId", "rank", "recommendation", "ownerStatus", "nct", "sourceUrl", "finding", "issue")
        queue = sorted(read(QUEUE)["families"], key=lambda row: row["rank"])
        projected = transaction([{"statement": "MATCH (:ReviewScreen {id:'screen:2026-12-02:oral-nr'})"
                                               "-[:QUEUES]->(f) RETURN f.id, f.rank, f.recommendation, f.ownerStatus,"
                                               " f.nct, f.sourceUrl, f.finding, f.issue ORDER BY f.rank"}])[0]["data"]
        if [record["row"] for record in projected] != [[r.get(k) for k in fields] for r in queue]:
            raise RuntimeError("Review cards differ from the dated queue. Refresh with --queue and recheck.")
        print(json.dumps({"starterQueryRows": sizes, "nodes": stats[0]["data"][0]["row"][0],
                          "relationships": stats[1]["data"][0]["row"][0],
                          "queueByDecision": [x["row"] for x in stats[2]["data"]]}, indent=2))
        return
    graph = Projection()
    add_roster(graph)
    add_fixtures(graph)
    add_inspection(graph)
    if args.queue:
        add_queue(graph)
        add_followup(graph)
    add_reader_examples(graph)
    transaction([{"statement": "CREATE CONSTRAINT trial_preview_id IF NOT EXISTS "
                              "FOR (n:ReviewNode) REQUIRE n.id IS UNIQUE"}])
    statements = graph.statements()
    for result, stmt in zip(transaction(statements), statements, strict=True):
        if result["data"][0]["row"][0] != len(stmt["parameters"]["rows"]):
            raise RuntimeError("Incomplete review projection")
    print(f"Projected {sum(map(len, graph.nodes.values()))} review nodes and "
          f"{sum(map(len, graph.edges.values()))} relationships.")


if __name__ == "__main__":
    main()
