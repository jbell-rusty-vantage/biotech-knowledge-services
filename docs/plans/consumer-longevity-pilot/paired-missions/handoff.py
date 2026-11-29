"""Prepare the next local Eve mission's inputs from harness-reviewed stage outputs."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from compose import STAGES, TABLES


def digest(data):
    return sha256(data).hexdigest()


def prepare(store, run, code):
    stage = next(s for s in STAGES if s[0] == code)
    parents = stage[3]
    if not parents:
        raise ValueError("Discovery starts from the company identity alone")
    root = store.resolve() / "missions"
    target = root / f"{run}-{code}" / "artifacts"
    target.mkdir(parents=True, exist_ok=True)
    manifest = dict(stage=code, company=stage[1], parents=[])
    with TemporaryDirectory(dir=target) as scratch:
        packet = Path(scratch) / "input"
        packet.mkdir()
        for parent in parents:
            mid = f"{run}-{parent}"
            prior = root / mid / "artifacts"
            review = json.loads((store / "harness-reviews" / (mid + ".json")).read_bytes())
            raw = (prior / "result.json").read_bytes()
            index = json.loads(raw)
            report = (prior / "report.md").read_bytes()
            if (review["missionId"] != mid or review["decision"] != "accepted-for-handoff"
                    or review["resultSha256"] != digest(raw) or review["reportSha256"] != digest(report)
                    or index["company"] != stage[1] or index["stage"] != parent):
                raise ValueError(f"Unreviewed or changed inputs for {mid}")
            dest = packet / parent
            dest.mkdir()
            (dest / "result.json").write_bytes(raw)
            (dest / "report.md").write_bytes(report)
            (dest / "review.json").write_text(json.dumps(review),encoding="utf8")
            expected = set(TABLES[parent].split(", ")) | {"sources", "gaps"}
            found, paths, source_ids, referenced = set(), set(), set(), set()
            row_keys = set()
            for item in index["shards"]:
                path = item["path"]
                if not re.fullmatch(r"data/[A-Za-z0-9_-]+\.json", path) or path in paths:
                    raise ValueError(f"Invalid or duplicate shard path in {mid}: {path}")
                paths.add(path)
                original = (prior / path).resolve()
                if not original.is_relative_to(prior.resolve()):
                    raise ValueError("Shard escapes its mission directory")
                data = original.read_bytes()
                rows = json.loads(data)
                if (digest(data) != item["sha256"] or not isinstance(rows, list)
                        or len(rows) != item["count"] or len(data) >= 32000):
                    raise ValueError(f"Shard count, size or digest mismatch in {mid}: {path}")
                table = item["table"]
                for row in rows:
                    identity = row["sourceId"] if table == "sources" else row["rowId"]
                    if not isinstance(identity, str) or not identity or (table, identity) in row_keys:
                        raise ValueError(f"Missing or duplicate identifier in {mid}/{table}")
                    row_keys.add((table, identity))
                    if table == "sources":
                        source_ids.add(identity)
                    else:
                        refs = row["sourceRefs"]
                        if not isinstance(refs, list) or not isinstance(row["upstreamIds"], list):
                            raise ValueError(f"Invalid references on {mid}/{identity}")
                        if row["status"] == "supported" and not refs:
                            raise ValueError(f"Supported row lacks evidence: {mid}/{identity}")
                        referenced.update(refs)
                (dest / "data").mkdir(exist_ok=True)
                (dest / path).write_bytes(data)
                found.add(item["table"])
            if found != expected:
                raise ValueError(f"Unexpected or missing tables for {mid}: {found ^ expected}")
            if referenced - source_ids:
                raise ValueError(f"Unknown source references in {mid}: {referenced - source_ids}")
            manifest["parents"].append(dict(missionId=mid, contractRevision=review["contractRevision"],
                result=f"input/{parent}/result.json", resultSha256=digest(raw),
                report=f"input/{parent}/report.md", reportSha256=digest(report),
                review=f"input/{parent}/review.json", shardRoot=f"input/{parent}/",
                worklist=review["worklist"], held=review["held"]))
        (packet / "handoff.json").write_text(json.dumps(manifest,indent=2),encoding="utf8")
        final = target / "input"
        if final.exists():
            def inventory(folder):
                return {p.relative_to(folder):digest(p.read_bytes()) for p in folder.rglob("*") if p.is_file()}
            if inventory(final) != inventory(packet):
                raise ValueError("Different inputs already present; use a fresh mission ID")
        else:
            packet.rename(final)
    return final / "handoff.json"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--store", required=True, type=Path, help="EVE_LOCAL_STORE of the dedicated local run")
    parser.add_argument("--run", default="paired-evidence-v1")
    parser.add_argument("stage", choices=["s2","s3","d2","d3"])
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z][a-z0-9_-]{0,43}", args.run):
        parser.error("Invalid run prefix")
    print(prepare(args.store,args.run,args.stage))
