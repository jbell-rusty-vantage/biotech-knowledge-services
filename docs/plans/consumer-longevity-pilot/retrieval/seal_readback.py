"""Independently verify the pilot's detached Ed25519 seal, observation-family bytes and judge records."""

import base64
import hashlib
import json
import re
from pathlib import Path
import psycopg
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

HERE = Path(__file__).resolve().parent
record = json.loads((HERE / "ks-source-judgment.json").read_text())
root = HERE.parents[3] / ".scratch/consumer-longevity-pilot/verification-component"
run = root / (root / "last-verified-run.txt").read_text(encoding="ascii").strip()
results = json.loads((run / "results.json").read_text())
database = json.loads((run / "ks-host.jsonl").read_text(encoding="utf8").splitlines()[0])["value"]["database"]
if not re.fullmatch("qualia_fixture_[0-9a-f]{12}", database):
    raise ValueError("unexpected database")
canonical = lambda value: json.dumps(
    value, sort_keys=True, ensure_ascii=False, separators=(",", ":")
).encode()
digest = lambda data: "sha256:" + hashlib.sha256(data).hexdigest()
with psycopg.connect(
    host="127.0.0.1",
    port=15437,
    dbname=database,
    user="postgres",
    password=(root / "local.password").read_text(),
) as db:
    db.execute("SET TRANSACTION READ ONLY")
    tenant, runid = results["report"]["tenant"], results["seal"]["runId"]
    query = """SELECT m.manifest,m.manifest_digest,m.signer,m.signer_context,m.signing_key_id,m.signature,k.public_key,k.status
    FROM knowledge_verification.run_manifest m JOIN knowledge_verification.seal_signing_key k ON k.key_id=m.signing_key_id
    WHERE m.tenant_id=%s AND m.run_id=%s AND m.sequence=1"""
    manifest, md, signer, ctx, kid, sig, pub, status = db.execute(query, (tenant, runid)).fetchone()
    assert (
        status == "active"
        and digest(canonical(manifest)) == md == results["seal"]["head"] == record["seal"]["head"]
    )
    signed = dict(manifestDigest=md, signer=signer, signedAt=ctx["signedAt"], keyId=kid)
    Ed25519PublicKey.from_public_bytes(bytes(pub)).verify(bytes(sig), canonical(signed))
    ref = next(f["ref"] for f in manifest["families"] if f["family"] == "observations")
    raw = bytes(
        db.execute(
            "SELECT inline_bytes FROM knowledge_verification.artifact_custody WHERE tenant_id=%s AND digest=%s",
            (tenant, ref["digest"]),
        ).fetchone()[0]
    )
    assert digest(raw) == ref["digest"]
    accepted = json.loads(raw)["value"]
    obs = db.execute(
        "SELECT digest,record FROM knowledge_verification.observation WHERE tenant_id=%s AND run_id=%s ORDER BY seq",
        (tenant, runid),
    ).fetchall()
    assert (
        len(obs) == len(accepted)
        and set(accepted) == {d for d, r in obs}
        and all(digest(canonical(r)) == d for d, r in obs)
    )
package = dict(
    signed=signed,
    manifest=manifest,
    keyStatus=status,
    publicKeyHex=bytes(pub).hex(),
    signatureHex=bytes(sig).hex(),
    observationsFamilyBase64=base64.b64encode(raw).decode(),
    observations=[dict(digest=d, record=r) for d, r in obs],
)
(run / "verified-seal.json").write_bytes((json.dumps(package, indent=2) + "\n").encode())
print(
    json.dumps(
        dict(
            keyId=kid, head=md, observations=len(obs), signatureVerified=True, observationDigestsVerified=True
        )
    )
)
