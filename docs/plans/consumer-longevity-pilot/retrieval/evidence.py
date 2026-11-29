"""Index two public source editions using the KS local embedding port; optional loopback search for Eve."""

import argparse
import hashlib
import json
import math
import os
import re
import secrets
import sqlite3
import subprocess
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
BKS = HERE.parents[3]
KS = BKS.parents[1] / "platform/agent-knowledge-services"
PILOT = BKS / ".scratch/consumer-longevity-pilot"
RUN = PILOT / "embeddings"
MODEL = "openai/text-embedding-3-small"
SPACE = "public-consumer-docs/direct-openai-small-256/v1"
QUOTE = "Consider supplements like ALA, berberine, or dihydroberberine"
CASES = [
    ("E1", "HbA1c dihydroberberine recommendations", "DXR04-14"),
    ("E2", "glycated hemoglobin average blood sugar supplements berberine", "DXR04-14"),
    ("E3", "fisetin Rhus succedanea quantity per serving", "DSLD320866-1"),
    ("E4", "Quercefit amount form serving", "DSLD320866-2"),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def documents():
    proof = read(HERE.parent / "document-proof.json")
    dx = PILOT / "DXR04"
    if sha((dx / "source.pdf").read_bytes()) != proof["sourceSha256"]:
        raise ValueError("archived report edition changed")
    chunks = [
        json.loads(s)
        for s in (dx / (proof["textVersionHash"] + "-chunks.jsonl")).read_text(encoding="utf8").splitlines()
    ]
    text = "".join(row["text"] for row in chunks)
    if sha(text.encode()) != proof["textVersionHash"] or len(chunks) != 22:
        raise ValueError("DXR04 chunk set mismatch")
    result = []
    for row in chunks:
        loc = {
            k: row[k]
            for k in (
                "chunkIndex",
                "startOffset",
                "endOffset",
                "textVersionHash",
                "snapshotHash",
                "chunkerVersion",
            )
        }
        loc.update(url=proof["source"], offsetUnit="Unicode code point")
        if row["chunkIndex"] == 14:
            loc.update(
                page=16,
                row="HbA1c",
                evidenceStart=proof["locatorWitness"]["startOffset"],
                evidenceEnd=proof["locatorWitness"]["endOffset"],
            )
        result.append(dict(id=f"DXR04-{row['chunkIndex']}", text=row["text"], locator=loc))
    label = PILOT / "public/label-320866"
    source = (label / "source.bin").read_bytes()
    manifest = read(label / "manifest.json")
    if (
        sha(source) != manifest["sourceSha256"]
        or sha(source) != "7de02c56875871d763c6de3b06ada3ccd4373780f65206ac70c87b9032cdc96c"
    ):
        raise ValueError("label edition changed")
    edition = json.loads(source)
    for i, row in enumerate(edition["ingredientRows"]):
        text = edition["fullName"] + "\n" + json.dumps(row, ensure_ascii=False, sort_keys=True)
        result.append(
            dict(
                id=f"DSLD320866-{i+1}",
                text=text,
                locator=dict(
                    url=manifest["url"],
                    snapshotHash=sha(source),
                    textVersionHash=sha(text.encode()),
                    chunkerVersion="dsld-json-row/sorted-keys/v1",
                    jsonPointer=f"/ingredientRows/{i}",
                    row=row["name"],
                ),
            )
        )
    return result


class Bridge:
    def __init__(self):
        self.child = subprocess.Popen(
            ["node", "packages/retrieval/examples/embeddings/local-jsonl.mjs"],
            cwd=KS,
            env={**os.environ, "KS_EMBEDDING_PROVIDER": "direct-openai"},
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            encoding="utf8",
        )
        self.n = 0

    def embed(self, inputs):
        if self.n >= 30 or sum(len(txt.encode()) for _, txt in inputs) > 75_000:
            raise ValueError("local batch ceiling")
        self.n += 1
        req = dict(
            vectorSpaceVersionId=SPACE,
            modelSlug=MODEL,
            expectedDimensions=256,
            idempotencyKey="pilot-" + sha(json.dumps(inputs).encode()),
            inputs=[dict(projectionId=i, text=t) for i, t in inputs],
        )
        self.child.stdin.write(json.dumps(req) + "\n")
        self.child.stdin.flush()
        out = json.loads(self.child.stdout.readline())
        if not out["ok"]:
            raise RuntimeError(out["error"])
        r = out["receipt"]
        with (RUN / "receipts.jsonl").open("a", encoding="utf8") as f:
            f.write(json.dumps(r) + "\n")
        return r

    def close(self):
        self.child.stdin.close()
        self.child.wait(timeout=20)


def brief(r):
    return {
        **{
            k: r[k]
            for k in (
                "modelSlug",
                "expectedDimensions",
                "vectorSpaceVersionId",
                "inputManifestDigest",
                "outputManifestDigest",
                "usageTokens",
                "costUsd",
                "costBasis",
                "latencyMs",
                "observedProviderRoute",
                "retryHistory",
            )
        },
        "cacheHits": sum(i["cached"] for i in r["items"]),
        "items": len(r["items"]),
        "requestFingerprint": sha(r["requestId"].encode()),
    }


class Index:
    def __init__(self, records, vectors):
        self.rows = {r["id"]: r for r in records}
        self.vectors = {item["projectionId"]: item["embedding"] for item in vectors}
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE VIRTUAL TABLE docs USING fts5(id UNINDEXED, text)")
        self.db.executemany("INSERT INTO docs VALUES (?,?)", [(r["id"], r["text"]) for r in records])

    def lexical(self, query):
        terms = re.findall(r"[A-Za-z0-9]+", query.lower())
        return (
            [
                r[0]
                for r in self.db.execute(
                    "SELECT id FROM docs WHERE docs MATCH ? ORDER BY bm25(docs),id",
                    (" OR ".join('"' + t + '"' for t in terms),),
                )
            ]
            if terms
            else []
        )

    def rank(self, query, vector):
        lexical = self.lexical(query)
        norm = math.sqrt(sum(v * v for v in vector))

        def cosine(v):
            return sum(a * b for a, b in zip(v, vector, strict=True)) / (
                norm * math.sqrt(sum(a * a for a in v))
            )

        semantic = sorted(self.vectors, key=lambda k: -cosine(self.vectors[k]))
        scores = {}
        for ranking in (lexical, semantic):
            for i, k in enumerate(ranking[:10], 1):
                scores[k] = scores.get(k, 0) + 1 / (60 + i)
        return dict(
            lexical=lexical[:5], vector=semantic[:5], hybrid=sorted(scores, key=lambda k: -scores[k])[:5]
        )


def search(index, query, bridge):
    try:
        receipt = bridge.embed([("query", query)])
    except (RuntimeError, ValueError, OSError) as failure:
        ranks = index.lexical(query)[:5]
        return dict(
            ok=True,
            mode="lexical-only",
            degraded=True,
            reason=type(failure).__name__,
            ranked={"lexical": ranks},
            hits=[index.rows[i] for i in ranks[:3]],
            usage=None,
        )
    ranks = index.rank(query, receipt["items"][0]["embedding"])
    return dict(
        ok=True,
        mode="hybrid",
        degraded=False,
        ranked=ranks,
        hits=[index.rows[i] for i in ranks["hybrid"][:3]],
        usage=brief(receipt),
    )


def test_fallback():
    class Unavailable:
        def embed(self, _):
            raise RuntimeError("fixture: embedding transport unavailable")

    data = read(RUN / "local-index.json")
    index = Index(data["records"], data["items"])
    trials = []
    for case, query, gold in CASES:
        result = search(index, query, Unavailable())
        assert (
            result["degraded"] and result["mode"] == "lexical-only" and result["ranked"]["lexical"][0] == gold
        )
        trials.append(dict(case=case, gold=gold, ranked=result["ranked"], mode=result["mode"]))
    dump(
        HERE / "evidence-fallback.json",
        dict(scope="local injected embedding unavailability; same search entrypoint as Eve", cases=trials),
    )


def build():
    records = documents()
    bridge = Bridge()
    try:
        batch = [(r["id"], r["text"]) for r in records]
        smoke = bridge.embed(batch[:1])
        cold = bridge.embed(batch)
        warm = bridge.embed(batch)
        if warm["outputManifestDigest"] != cold["outputManifestDigest"] or warm["usageTokens"] != 0:
            raise RuntimeError("cache replay drift")
        index = Index(records, cold["items"])
        query_inputs = [(case, query) for case, query, _ in CASES]
        queries = bridge.embed(query_inputs)
        query_replay = bridge.embed(query_inputs)
        original = records[14]
        revised = original["text"].replace("HbA1c Normal", "HbA1c (normalized heading)")
        changed = bridge.embed([("synthetic-reextraction", revised)])
        if (
            changed["items"][0]["cached"]
            or changed["items"][0]["inputDigest"] == cold["items"][14]["inputDigest"]
        ):
            raise RuntimeError("changed input was reused")
        dump(RUN / "local-index.json", dict(records=records, items=cold["items"]))
        scores = []
        for (case, q, gold), item in zip(CASES, queries["items"], strict=True):
            ranked = index.rank(q, item["embedding"])
            scores.append(
                dict(
                    case=case,
                    query=q,
                    gold=gold,
                    expectedLocator=index.rows[gold]["locator"],
                    ranked=ranked,
                    top1={k: v[0] == gold for k, v in ranked.items()},
                )
            )
        # Row and page are separately checked against the archived PDF; no mapping from a chunk rank alone.
        import pymupdf

        pdf = pymupdf.open(PILOT / "DXR04/source.pdf")
        fold = lambda t: " ".join(t.lower().split())

        def clean_page(page):
            return fold(page.get_text()).replace("• ", "")

        pages = [p.number + 1 for p in pdf if fold(QUOTE) in clean_page(p)]
        page16 = clean_page(pdf[15])
        page15 = clean_page(pdf[14])
        page16_row = "hba1c" in page16 and fold(QUOTE) in page16
        page15_wrong = "hba1c" not in page15 and fold(QUOTE) in page15
        if not (pages == [15, 16] and page16_row and page15_wrong):
            raise ValueError("repeat quote / page evidence changed")
        public = dict(
            scope="Codex harness, two public source editions, exact local cosine and SQLite FTS5; no graph writes",
            receipts=[brief(r) for r in (smoke, cold, warm, queries, query_replay, changed)],
            sources=records
            and [
                dict(id=r["id"], locator=r["locator"], inputDigest=cold["items"][i]["inputDigest"])
                for i, r in enumerate(records)
            ],
            cases=scores,
            safeguards=dict(
                repeatedQuotePages=pages,
                quoteOnly="ambiguous",
                hba1cRowPage=16,
                wrongPageRejected=15,
                inventedBenefit=(
                    "not_found"
                    if "Berberine doubled lifespan" not in "".join(r["text"] for r in records)
                    else "unexpected_match"
                ),
                changedTextVersion=dict(
                    scope="synthetic heading normalization",
                    old=original["locator"]["textVersionHash"],
                    derivedChunkTextHash=sha(revised.encode()),
                ),
            ),
        )
        dump(HERE / "evidence-result.json", public)
        print(
            json.dumps(
                dict(
                    cases=[s["top1"] for s in scores],
                    usage=sum(r["usageTokens"] for r in public["receipts"]),
                    cost=sum(r["costUsd"] for r in public["receipts"]),
                )
            )
        )
    finally:
        bridge.close()


def serve():
    data = read(RUN / "local-index.json")
    index = Index(data["records"], data["items"])
    tokenfile = RUN / "eve-search.token"
    if not tokenfile.exists():
        tokenfile.write_text(secrets.token_hex(32), encoding="ascii")
    token = tokenfile.read_text(encoding="ascii").strip()
    bridge = Bridge()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            if self.path != "/search" or not secrets.compare_digest(
                self.headers.get("Authorization", ""), "Bearer " + token
            ):
                self.send_error(403)
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length < 4096:
                    raise ValueError("request size")
                q = json.loads(self.rfile.read(length))["query"]
                if not isinstance(q, str) or not 3 <= len(q) <= 350:
                    raise ValueError("query length")
                result = search(index, q, bridge)
                body = json.dumps(result).encode()
                with (RUN / "eve-searches.jsonl").open("a", encoding="utf8") as f:
                    f.write(
                        json.dumps(
                            dict(query=q, mode=result["mode"], ranked=result["ranked"], usage=result["usage"])
                        )
                        + "\n"
                    )
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(body)
            except Exception:
                self.send_error(422)

    try:
        HTTPServer(("127.0.0.1", 14021), Handler).serve_forever()
    finally:
        bridge.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--serve", action="store_true")
    parser.add_argument("--test-fallback", action="store_true")
    args = parser.parse_args()
    RUN.mkdir(exist_ok=True, parents=True)
    if args.serve:
        serve()
    elif args.test_fallback:
        test_fallback()
    else:
        build()
