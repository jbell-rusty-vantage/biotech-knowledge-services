"""Publish only aggregate Biotech coverage. Run with --help for the import contract."""
import argparse
import csv
import hashlib
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path

BKS = Path(__file__).resolve().parents[1]
ATLAS = BKS.parent / "docs/consumer-evidence-atlas"
SITE = BKS.parent / "sites/ecosystem-coverage/dist/coverage.json"
DOMAINS = ("Supplements", "Diagnostics")
FILES = [
    ("supplement-registry-us-companies", "Supplement label companies", "Supplements"),
    ("diagnostics-market-companies", "Diagnostic operator profiles", "Diagnostics"),
    ("diagnostics-panels", "Diagnostic result-field records", "Diagnostics"),
    ("diagnostics-algorithms", "Algorithm register entries", "Diagnostics"),
    ("report-gallery", "Public report previews", "Diagnostics"),
    ("study-provenance", "Study provenance records", "Both"),
]


def atlas_inventory():
    result = []
    for stem, label, domain in FILES:
        path = ATLAS / (stem + ".csv")
        with path.open(encoding="utf-8-sig", newline="") as file:
            count = sum(1 for _ in csv.DictReader(file))
        result.append(dict(file=path.name, label=label, domain=domain, count=count,
                           sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    return result


def aggregate(raw, catalog):
    if raw["schema"] != "biotech.coverage-ledger.v1" or raw["environment"] not in ("local", "production"):
        raise ValueError("Unknown ledger contract or environment")
    stamp = datetime.fromisoformat(raw["at"].replace("Z", "+00:00"))
    if stamp.utcoffset() is None:
        raise ValueError("Snapshot requires a timezone")
    for key in ("graphRef", "release", "scope"):
        if not isinstance(raw[key], str) or not raw[key].strip():
            raise ValueError(f"Missing {key}")
    if raw["scope"] != "consumer-longevity":
        raise ValueError("Only cumulative consumer-longevity inventories are comparable")
    known = {item["id"] for item in catalog["targets"]}
    measured = raw["observedTypes"]
    if not isinstance(measured, list) or not measured or len(measured) != len(set(measured)) or set(measured) - known:
        raise ValueError("Declare exactly which entity types were inventoried")
    stages = [stage["id"] for stage in catalog["stages"]]
    counts = {d: {k: [0] * len(stages) for k in measured} for d in ("All", *DOMAINS)}
    seen = set()
    for row in raw["entities"]:
        key = (row["type"], row["uid"])
        if key in seen or key[0] not in measured or not isinstance(key[1], str) or not key[1].strip():
            raise ValueError("Repeated or invalid identity; combine domain memberships first")
        seen.add(key)
        domains = row["domains"]
        if not isinstance(domains, list) or not domains or len(domains) != len(set(domains)) or set(domains) - set(DOMAINS):
            raise ValueError("Invalid domain membership")
        refs = row["proof"]
        if not isinstance(refs, dict) or set(refs) - set(stages):
            raise ValueError("Unknown proof stage")
        present = [s for s in stages if s in refs]
        if not present or present != stages[:len(present)] or any(not isinstance(refs[s], str) or not refs[s].strip() for s in present):
            raise ValueError("Each attained stage requires its evidence reference and all prior stages")
        for domain in ["All", *domains]:
            for i in range(len(present)):
                counts[domain][key[0]][i] += 1
    return dict(at=stamp.astimezone(timezone.utc).isoformat(), environment=raw["environment"],
                scope=raw["scope"], release=raw["release"], graphFingerprint=hashlib.sha256(raw["graphRef"].encode()).hexdigest()[:16],
                counts=counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, help="Full cumulative graph readback ledger for one environment")
    parser.add_argument("--site-data", type=Path, default=SITE)
    args = parser.parse_args()
    data = json.loads(args.site_data.read_text(encoding="utf-8"))
    data["baseline"] = atlas_inventory()
    if args.ledger:
        snapshot = aggregate(json.loads(args.ledger.read_text(encoding="utf-8-sig")), data)
        key = (snapshot["environment"], snapshot["at"])
        prior = next((s for s in data["history"] if (s["environment"], s["at"]) == key), None)
        if prior is not None and prior != snapshot:
            raise ValueError("Conflicting snapshot at an existing timestamp")
        if prior is None:
            data["history"].append(snapshot)
            data["history"].sort(key=lambda s: s["at"])
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=args.site_data.parent, delete=False) as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
        file.write("\n")
    os.replace(file.name, args.site_data)
    print(f"Exported {len(data['baseline'])} inventory measures and {len(data['history'])} graph snapshots")


if __name__ == "__main__":
    main()
