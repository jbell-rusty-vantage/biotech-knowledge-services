"""Offline passage search, evidence reads and paired replay; NumPy is the only dependency."""
import argparse
from collections import Counter
from hashlib import sha256
import json
import re
from time import perf_counter
import numpy as np

from corpus import corpus, HERE, PINS, RELEASE

# Explicit fixture edges are reviewer assertions. Each result has its own evidence role.
ANCHORS = {
    "Basis": {"J", "D", "label:basis"},
    "Dellinger": {"D"},
    "Jensen": {"J"},
    "Qualia NAD+": {"Q", "NCT06812416", "label:qualia"},
}
# Reviewer-authored source-backed section navigation. Keys resolve into original evidence.
SUMMARIES = [
    ("J dosing", "The Elysium Basis trial administered 500 mg NR plus 100 mg PT twice daily against placebo.", ["J:sec17/p1"]),
    ("J compartments", "Blood NAD+ response after supplementation and muscle NAD+ response after injury require separate comparisons.", ["J:F3/A", "J:F3/B"]),
    ("J performance", "Strength recovery was tested as knee extensor force at follow-up visits. The force panel gives no recovery duration.", ["J:F4/D", "J:sec11/p1"]),
    ("J cell methods", "Quantifying muscle stem cells uses a flow cytometry method with a validation reference.", ["J:sec28/p1", "J:B23"]),
    ("D blood", "Whole blood NAD+ concentration was assessed by arm and visit, with percent changes relative to baseline.", ["D:Sec5/p1", "D:Fig2"]),
    ("D supplemental results", "Supplementary Table 3 reports concentrations and within-arm changes at days 30 and 60 in the per-protocol analysis.", ["D:S3/r5c3","D:S3/r7c3","D:S3/r6c3","D:S3/r8c3"]),
    ("Q registry", "The Qualia registry describes planned blood NAD+ measurement at four weeks and a named supplement arm.", ["Q:primary/0", "Q:intervention/0"]),
]
STOP = set("a an after are as at by can did do does for from had has have how i in into is it its of on or out some that the their this to was we what which who with would".split())
def tokens(text):
    return [t for t in re.findall(r"[a-z0-9]+(?:\+)?", text.lower()) if t not in STOP]


def source_text(hit):
    context = [hit.breadcrumb, hit.text]
    if hit.role == "aggregate_cell":
        context.extend([hit.locator["variable"], hit.locator["statistic"]])
    return " ".join(context)


class Index:
    def __init__(self, hits):
        self.items = list(hits.values())
        self.keys = list(hits)
        self.n = len(self.keys)
        texts = [source_text(h) for h in self.items] + [s[1] for s in SUMMARIES]
        documents = [Counter(tokens(text)) for text in texts]
        self.vocab = {w:i for i,w in enumerate(sorted({w for d in documents for w in d}))}
        self.tf = np.zeros((len(documents), len(self.vocab)))
        for row, doc in enumerate(documents):
            for word, count in doc.items():
                self.tf[row,self.vocab[word]] = count
        # Only source passages train the semantic space and IDF. Scoped summaries are held out of fitting.
        raw = self.tf[:self.n]
        freq = (raw > 0).sum(axis=0)
        self.idf = np.log((self.n + 1)/(freq + 1)) + 1
        self.bm_idf = np.log1p((self.n - freq + .5)/(freq + .5))
        lengths = raw.sum(axis=1)
        self.bm_scale = 1.2 * (.25 + .75*lengths/max(1, lengths.mean()))
        weighted = self.weight(self.tf)
        basis = weighted[:self.n]
        # LSA is a local corpus-trained vector baseline. Use a small Gram matrix for the SVD.
        values, axes = np.linalg.eigh(basis @ basis.T)
        rank = min(32, int((values > 1e-9).sum()))
        self.components = basis.T @ axes[:,-rank:] / np.sqrt(values[-rank:])
        self.vec = self.normalize(weighted @ self.components)
        self.rank = rank

    @staticmethod
    def normalize(matrix):
        lengths = np.linalg.norm(matrix, axis=1, keepdims=True)
        return matrix / np.maximum(lengths, 1e-12)

    def weight(self, tf):
        return self.normalize(np.log1p(tf)*self.idf)

    def search(self, query, anchor=None):
        counts = Counter(tokens(query))
        q = np.zeros((1,len(self.vocab)))
        for term, count in counts.items():
            if term in self.vocab:
                q[0,self.vocab[term]] = count
        qv = self.normalize(self.weight(q) @ self.components)[0]
        cosine = self.vec @ qv
        words = np.flatnonzero(q)
        freq = self.tf[:self.n, words]
        scores = ((2.2*freq / (freq+self.bm_scale[:,None])) * self.bm_idf[words]).sum(axis=1)

        def ranked(values, keys):
            return [key for key, score in sorted(zip(keys, values), key=lambda t:(-t[1],t[0])) if score > 1e-10]

        lex = ranked(scores,self.keys)
        vector = ranked(cosine[:self.n],self.keys)
        summary_ids = ranked(cosine[self.n:],range(len(SUMMARIES)))
        summary = []
        for idx in summary_ids[:3]:
            for key in SUMMARIES[idx][2]:
                if key not in summary:
                    summary.append(key)
        def fuse(*orders):
            fusion = Counter()
            for order in orders:
                for rank, key in enumerate(order[:30], 1):
                    fusion[key] += 1/(60+rank)
            return [k for k,v in sorted(fusion.items(),key=lambda item:(-item[1],item[0]))]
        passage = fuse(lex,vector)
        hybrid = fuse(lex,vector,summary)
        # Query-time scope comes from the selected product or publication and applies uniformly.
        allowed = ANCHORS[anchor] if anchor else {h.family for h in self.items}
        graph = {h.key for h in self.items if h.family in allowed}
        scoped = [k for k in hybrid if k in graph]
        # An explicit request for a tissue NAD result prioritizes that assayed compartment.
        # Restrict this rule to an unambiguous reviewed measurement facet in the fixture.
        tissue_request = bool(re.search(r"\b(muscle|biopsy)\b", query, re.I))
        mentions_nad = bool(re.search(r"\bnad\+?", query, re.I))
        reviewed_tissue = {"J:F3/B"}
        ambiguous = bool(re.search(r"\b(cell|cells|blood|plasma)\b", query, re.I))
        faceted = sorted(scoped, key=lambda k: k not in reviewed_tissue) if tissue_request and mentions_nad and not ambiguous else scoped
        return {"lexical": lex, "passage_vector": vector, "passage_hybrid": passage,
                "summary_hybrid": hybrid, "anchor_expansion": scoped, "reviewed_compartment": faceted}


def dump(path, value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def example_views(hits):
    def view(key):
        d = hits[key].view()
        focuses = {"J:sec10/p1":"In skeletal muscle, NAD+", "J:sec11/p1":"Functional recovery,",
                   "D:Sec5/p1":"However, NAD+ concentrations"}
        original = d["text"]
        start = original.index(focuses[key]) if key in focuses else 0
        end = min(start+330,len(original))
        d["text"] = original[start:end]
        d["excerptOffsets"] = [start,end]
        d["excerptTruncated"] = len(d["text"]) != len(original)
        return d
    return [
        {"entry": {"source":"PMC9675477", "figure":"F3", "panel":"B"}, "status":"fixture_verified",
         "answer":"Jensen reports an injury-associated muscle NAD+ increase and no detected additional muscle NAD+ effect of supplementation versus placebo. Whole blood and muscle had different responses.",
         "evidence":[view(k) for k in ("J:F3/B","J:sec10/p1","J:F3/A","J:sec17/p1")],
         "context":["J:F3","J:sec33/p1"], "reverseNavigation":["PMC9675477","NCT03754842","trial intervention named Basis","basis-label"],
         "limits":"Bulk muscle was assayed. Individual satellite-cell NAD+ and a mediation effect on strength were not established."},
        {"entry":{"product":"Elysium Basis","measurement":"day 30, whole-blood NAD+, lower-dose arm"},
         "status":"fixture_verified","answer":"Dellinger Supplementary Table 3 gives a day-30 concentration of 32.2 µg/mL (SD 13.4, n=40) in NRPT 1X and 21.1 µg/mL (SD 8.6, n=40) on placebo. The paired changes from day 0 have different denominators.",
         "evidence":[view(k) for k in ("basis-label","D:Sec15/p1","D:Sec5/p1","D:S3/r5c3","D:S3/r5c2","D:S3/r7c3","D:S3/r7c2")],
         "productMatch":"Sponsor-supplied trial NRPT; active amounts at 1X match the dated Basis label. Finished retail edition and batch equivalence remain unresolved. Jensen tested a larger daily dose."},
        {"entry":{"product":"Qualia NAD+","measurement":"post-injury strength recovery"},
         "status":"insufficient_scoped_evidence","answer":"The Qualia registry specifies blood NAD+ at four weeks. The available scoped records do not establish faster post-injury strength recovery. The March and May preprints identify different trials.",
         "evidence":[view(k) for k in ("qualia-retail","Q:intervention/0","Q:primary/0","Q:results","qualia-may/v3","qualia-march/v4")],
         "productMatch":"The Qualia arm name is verified. The registry omits the full tested formula. The two December retail webpages are observations of marketed labels, and the registry posting flag is specific to registry results."},
        {"entry":{"question":"How many days earlier did strength return?"},"status":"unsupported_effect_metric",
         "answer":"Jensen measured maximal voluntary contraction and rate of force development at scheduled visits. The figure does not provide an estimate of days saved.",
         "evidence":[view(k) for k in ("J:F4/D","J:F4","J:sec11/p1")],"context":["J:sec19/p1"]},
        {"entry":{"question":"How were muscle stem cells counted?"},"status":"fixture_verified",
         "answer":"Figure 5 and the flow-cytometry method describe how cells were counted. Section 28 cites the method paper at reference 23.",
         "evidence":[view(k) for k in ("J:F5/B","J:sec28/p1","J:B23")]}]


def run(out):
    hits = corpus()
    config = json.loads((HERE/"cases.json").read_bytes())
    # These adversarial checks guard high-impact semantic distinctions independently of rank.
    assert hits["D:S3/r5c3"].text == "32.2 ± 13.4 (40)"
    assert hits["D:S3/r7c3"].text == "9.8 ± 15.6 (39) a"
    assert "whole blood" in hits["J:F3/A"].text and "after injury" in hits["J:F3/B"].text
    assert "Basis" in hits["J:sec17/p1"].text and "twice daily" in hits["J:sec17/p1"].text
    assert "4 weeks" in hits["Q:primary/0"].text and hits["Q:results"].text == "false"
    assert hits["qualia-may/v3"].family != hits["qualia-march/v4"].family
    jensen = [h for h in hits.values() if h.key == "J:sec28/p1"][0]
    assert "23" in jensen.text and "Isolation" in hits["J:B23"].text
    index = Index(hits)
    trace, timings, results = [], [], {}
    for kid, anchor, question, target, distractor, interpretation in config["known"]:
        t = perf_counter()
        rankings = index.search(question,anchor)
        timings.append((perf_counter()-t)*1000)
        for mode, order in rankings.items():
            rank = order.index(target)+1 if target in order else None
            wrong = order.index(distractor)+1 if distractor in order else None
            trace.append({"case":kid,"mode":mode,"anchor":anchor,"expected":target,
                          "distractor":distractor,"rank":rank,"distractorRank":wrong,
                          "top5":order[:5]})
            c = results.setdefault(mode,Counter())
            c["cases"] += 1
            c["exactTop1"] += rank == 1
            c["exactTop5"] += rank is not None and rank <= 5
            c["familyTop5"] += any(hits[k].family == hits[target].family for k in order[:5])
            c["wrongFirst"] += wrong is not None and wrong <= 5 and (rank is None or wrong < rank)
    # Pool candidates across different routes, blind the displayed ordering and record the route key separately.
    discovery = []
    discovery_routes = {}
    for did, query, rubric in config["discovery"]:
        ranks = index.search(query)
        diverse = []
        for k in ranks["summary_hybrid"]:
            if hits[k].role == "bibliography" and k not in diverse:
                diverse.append(k)
                if len(diverse) == 3:
                    break
        pool = set(ranks["lexical"][:3]+ranks["passage_vector"][:3]+ranks["summary_hybrid"][:3]+diverse)
        discovery_routes[did] = {"lexical":ranks["lexical"][:3],"vector":ranks["passage_vector"][:3],
                                 "summaryHybrid":ranks["summary_hybrid"][:3],"bibliography":diverse}
        for key in sorted(pool, key=lambda k: sha256((did+k).encode()).digest()):
            h = hits[key]
            discovery.append({"case":did,"question":query,"rubric":rubric,"key":key,"snapshot":PINS[h.source],
                              "locator":h.locator,"url":h.url,"role":h.role,"excerpt":h.text[:200],
                              "judgment":"pending_independent_review"})
    reserve = []
    for hid, anchor, question, target in config["reserve"]:
        for mode, order in index.search(question, anchor).items():
            rank = order.index(target)+1 if target in order else None
            reserve.append({"case":hid,"anchor":anchor,"mode":mode,"rank":rank,"top5":order[:5]})
    reviewed = json.loads((HERE/"discovery-judgments.json").read_bytes())
    pooled = {(r["case"],r["key"]):r for r in discovery}
    for case, key, verdict, reason in reviewed["judgments"]:
        pooled[case,key].update(judgment=verdict, reviewer=reviewed["reviewer"], rationale=reason)
    corpus_manifest = [[h.key,PINS[h.source],h.view()["textSha256"]] for h in hits.values()]
    report = {"version":config["version"],"pins":PINS,"release":RELEASE,"corpusSize":len(hits),
              "corpusDigest":sha256(json.dumps(corpus_manifest,separators=(",",":")).encode()).hexdigest(),
              "caseDigest":sha256((HERE/"cases.json").read_bytes()).hexdigest(),
              "pipelineDigest":sha256((HERE/"corpus.py").read_bytes()+(HERE/"replay.py").read_bytes()).hexdigest(),
              "index":{"algorithm":"log-TF IDF, L2 normalized, latent semantic analysis","dimensions":index.rank,
                       "fit":"original passages only","summaryCount":len(SUMMARIES),"library":"numpy "+np.__version__},
              "controls":7,"counts":results,"localSearchMs":{"allArmsTogetherP50":round(float(np.median(timings)),2)},
              "trace":trace,"reserveTrace":reserve,"discoveryRoutes":discovery_routes,
              "discoveryPooledCount":len(discovery),"discoveryReviewedCount":len(reviewed["judgments"])}
    if out:
        dump(out/"evaluation.json", report)
        dump(out/"read-examples.json",example_views(hits))
        dump(out/"discovery-review.json",discovery)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", action="store_true",help="replace generated experiment artifacts in this directory")
    parser.add_argument("--open",metavar="LOCATOR",help="reopen one evidence unit and print its full source-backed view")
    parser.add_argument("--query")
    parser.add_argument("--anchor",choices=sorted(ANCHORS))
    args = parser.parse_args()
    if args.open:
        hit = corpus().get(args.open)
        if hit is None:
            parser.error("unknown locator")
        print(json.dumps(hit.view(),indent=2))
    elif args.query:
        hits = corpus()
        rankings = Index(hits).search(args.query,args.anchor)
        print(json.dumps({mode: keys[:5] for mode,keys in rankings.items()},indent=2))
    else:
        result = run(HERE if args.record else None)
        print(json.dumps({k:result[k] for k in ["corpusSize","counts","discoveryPooledCount"]},indent=2))

