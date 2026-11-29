"""Audit the US11969408B2 study formulation and Timeline retail edition using native KS K01."""

import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import uuid

from verify_row import COMPONENT, HERE, KS, PILOT, generate, write

SOURCES = {
    "patent": "e55027306d6c640d0ec255442afeba1247a2bc176a450b30990fee42f8ea4b5c",
    "timeline": "a4d8f208e91b39c83d894d21fc53cda88a603217961dfaf4ea1343ca59a80091",
}


def digest(value):
    return hashlib.sha256(value).hexdigest()


def load_inputs(with_heading=True):
    sources = {}
    for name, edition in SOURCES.items():
        folder = PILOT / "public" / name
        manifest = json.loads((folder / "manifest.json").read_bytes())
        raw, text = (folder / "source.bin").read_bytes(), (folder / "text.txt").read_bytes()
        if (
            digest(raw) != edition
            or digest(text) != manifest["textSha256"]
            or manifest["sourceSha256"] != edition
        ):
            raise ValueError("Source edition mismatch: " + name)
        sources[name] = (manifest, text.decode())
    patent = sources["patent"][1]
    begin = patent.index("Example 2: Urolithin A Dosage Form")
    end = patent.index("Example 3: Clinical Study", begin)
    example = patent[begin:end].rstrip()
    product = next(line for line in patent[end:].splitlines() if "as described in Example 2 above" in line)
    if with_heading:
        product = patent[end : patent.index(product, end) + len(product)]
    retail = next(
        line for line in sources["timeline"][1].splitlines() if "Take two vegan softgels daily" in line
    )
    candidates = [
        (
            "example-formulation",
            "patent",
            example,
            "Example 2 of US11969408B2 describes a 250 mg urolithin A softgel with an 830 mg fill containing lecithin, medium-chain triglycerides and glycerol monostearate, and a separate 270 mg shell containing gelatin.",
        ),
        (
            "study-bridge",
            "patent",
            product,
            "Example 3 identifies an 1100 mg softgel containing 250 mg of urolithin A made as described in Example 2 as its investigational study product.",
        ),
        (
            "retail-edition",
            "timeline",
            retail,
            "Timeline describes the recommended 500 mg daily dose of its retail Mitopure product as two vegan softgels.",
        ),
        (
            "commercial-transfer",
            "timeline",
            retail,
            "The Timeline vegan softgels currently sold to consumers use the same 270 mg gelatin shell specified in patent Example 2 for the investigational formulation.",
        ),
    ]
    claims, locators = [], {}
    for name, src, quote, statement in candidates:
        manifest, text = sources[src]
        if text.count(quote) != 1:
            raise ValueError("Ambiguous versioned selector: " + name)
        start = text.index(quote)
        claims.append(
            dict(
                id=name,
                statement=statement,
                quote=quote,
                sourceUrl=manifest["url"],
                qualifiers=dict(negation=False, causalClaim="none"),
            )
        )
        locators[name] = dict(
            source=src, start=start, end=start + len(quote), selectedSha256=digest(quote.encode())
        )
    return sources, claims, locators


def verify_seal(run, report, seal):
    import psycopg
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

    database = json.loads((run / "ks-host.jsonl").read_text(encoding="utf8").splitlines()[0])["value"][
        "database"
    ]
    if not re.fullmatch("qualia_fixture_[0-9a-f]{12}", database):
        raise ValueError("Expected a disposable KS verification database")

    def canonical(x):
        return json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()

    with psycopg.connect(
        host="127.0.0.1",
        port=15437,
        dbname=database,
        user="postgres",
        password=(COMPONENT / "local.password").read_text(),
    ) as conn:
        conn.execute("SET TRANSACTION READ ONLY")
        params = (report["tenant"], seal["runId"])
        record = conn.execute(
            """SELECT m.manifest,m.signer,m.signer_context,m.signature,k.key_id,k.public_key,k.status
           FROM knowledge_verification.run_manifest m JOIN knowledge_verification.seal_signing_key k ON k.key_id=m.signing_key_id
           WHERE m.sequence=1 AND m.tenant_id=%s AND m.run_id=%s""",
            params,
        ).fetchone()
        manifest, signer, context, sig, kid, key, status = record
        if status != "active" or "sha256:" + digest(canonical(manifest)) != seal["head"]:
            raise ValueError("Sealed manifest mismatch")
        signed = dict(manifestDigest=seal["head"], signer=signer, signedAt=context["signedAt"], keyId=kid)
        Ed25519PublicKey.from_public_bytes(bytes(key)).verify(bytes(sig), canonical(signed))
        ref = next(f["ref"] for f in manifest["families"] if f["family"] == "observations")
        artifact = bytes(
            conn.execute(
                "SELECT inline_bytes FROM knowledge_verification.artifact_custody WHERE tenant_id=%s AND digest=%s",
                (params[0], ref["digest"]),
            ).fetchone()[0]
        )
        observations = conn.execute(
            "SELECT digest,record FROM knowledge_verification.observation WHERE tenant_id=%s AND run_id=%s ORDER BY seq",
            params,
        ).fetchall()
        if (
            "sha256:" + digest(artifact) != ref["digest"]
            or len(observations) != seal["observations"]
            or set(json.loads(artifact)["value"]) != {d for d, r in observations}
            or any("sha256:" + digest(canonical(r)) != d for d, r in observations)
        ):
            raise ValueError("Signed observation-family membership or digest mismatch")
    package = dict(
        signed=signed,
        manifest=manifest,
        signature=bytes(sig).hex(),
        publicKey=bytes(key).hex(),
        observations=[dict(digest=d, record=r) for d, r in observations],
    )
    destination = run / "verified-seal.json"
    if destination.exists():
        if json.loads(destination.read_bytes()) != package:
            raise ValueError("Existing signed pack changed")
    else:
        write(destination, package)
    return dict(
        manifestDigest=seal["head"],
        activeKeySignatureVerified=True,
        observationDigestsVerified=len(observations),
    )


def summarize(run, claims, locators):
    """Join judgments to native frozen assertion identities and independently check the signed evidence."""
    stored = json.loads((run / "results.json").read_bytes())
    frozen = json.loads((run / "frozen.json").read_bytes())
    report, seal = stored["report"], stored["seal"]
    verified = verify_seal(run, report, seal)
    mapped = []
    for c in claims:
        a = next(
            a
            for a in frozen["assertions"]
            if a["id"].endswith("-assertion-" + c["id"]) and a["proposition"] == c["statement"]
        )
        [judgment] = a["judgments"]
        verdict = judgment["outcome"]["verdict"]
        mapped.append(
            dict(
                id=c["id"],
                statement=c["statement"],
                locator=locators[c["id"]],
                judgment=dict(
                    verdict=verdict,
                    rationale=judgment["rationale"],
                    qualification=judgment["outcome"]["qualification"],
                    unsupportedFacets=judgment["outcome"]["unsupportedFacets"],
                    digest=judgment["digest"],
                ),
            )
        )
    role_usage = {}
    for role in ("judge", "auditor"):
        u = json.loads((run / (role + "-provider.json")).read_bytes())["usage"]
        cached = u["input_tokens_details"]["cached_tokens"]
        cost = ((u["input_tokens"] - cached) * 2 + cached * 0.1 + u["output_tokens"] * 10) / 1_000_000
        role_usage[role] = dict(providerCalls=1, tokens=u["total_tokens"], estimatedUsd=round(cost, 6))
    auditor = stored["answers"]["auditor"]
    return dict(
        reportDigest=report["digest"],
        seal=verified,
        model="gpt-6.1-sol",
        roleUsage=role_usage,
        claims=mapped,
        auditor=dict(
            occurrences=len(auditor["occurrences"]),
            unitExplanations=len(auditor["unitExplanations"]),
            rationale=auditor["rationale"],
            limitations=auditor["limitations"],
        ),
    )


def main(inputs_only, original_excerpt, prior):
    sources, claims, locators = load_inputs(not original_excerpt)
    if inputs_only:
        print(json.dumps(locators))
        return
    run = COMPONENT / ("timeline-" + str(uuid.uuid4()))
    run.mkdir()
    origin = dict(
        kind="standalone",
        installationId=str(uuid.uuid4()),
        applicationId="biotech",
        tenantId=str(uuid.uuid4()),
        issuer="mission-control",
        subject="local-timeline-formulation",
        mission=None,
        recoveryAuthorityRef=None,
        invocationId=str(uuid.uuid4()),
        authenticatedAt=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    )
    write(
        run / "config.json",
        dict(origin=origin, keyPath=str(run / "issuer.private.json"), evidenceRoot=str(run)),
    )
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith(("BKS_", "KS_", "NEO4J_", "VERIFY_", "KNOWLEDGE_"))
    }
    env.pop("OPENAI_API_KEY", None)
    env["KS_AIENG_DB_ADMIN_DSN"] = (
        "postgresql://postgres:"
        + (COMPONENT / "local.password").read_text().strip()
        + "@127.0.0.1:15437/postgres"
    )
    with (run / "stderr.txt").open("w", encoding="utf8") as err:
        host = subprocess.Popen(
            [
                "node",
                "node_modules/tsx/dist/cli.mjs",
                "apps/verification-executor/src/knowledge-operation/tests/qualia-fixture-host.ts",
                str(run / "config.json"),
            ],
            cwd=KS,
            env=env,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=err,
            encoding="utf8",
        )

        def receive():
            while line := host.stdout.readline():
                if line.startswith("{"):
                    result = json.loads(line)
                    if "error" in result:
                        raise ValueError(str(result["error"])[:600])
                    return result
            raise RuntimeError("Local KS host exited")

        def ipc(action, **values):
            host.stdin.write(json.dumps(dict(action=action, **values)) + "\n")
            host.stdin.flush()
            return receive()

        def call(op, name, version, payload, upstream):
            return ipc(
                "call",
                request=dict(
                    actor="producer",
                    operation=op,
                    nativeContract=dict(name=name, version=version),
                    requestId="timeline:" + op,
                    payload=payload,
                    upstream=upstream,
                ),
            )["result"]

        try:
            if not receive().get("ready"):
                raise RuntimeError("Local KS component unavailable")
            for name, (manifest, text) in sources.items():
                ipc("capture", sourceUrl=manifest["url"], title=name, text=text)
            authored = dict(
                id="timeline-formulation-source-check",
                title="Investigational and retail softgel source identification",
                claims=claims,
                summary="Independently assess investigational formulation, study product, retail labelling and product identity.",
                limitations=[
                    "The evaluation is limited to the two cited source editions. A manufacturing-lot genealogy was not supplied for this comparison."
                ],
            )
            registration = ipc("prepare_report", input=authored)["registration"]
            report = call("report.register", "research-report", "v2", registration, [])["nativeReceiptRef"]
            answers = {}
            for role in ("judge", "auditor"):
                req = ipc("eval_request", role=role, report=report)
                output = generate(role, req, run)
                ipc("eval_submit", role=role, report=report, **output)
                answers[role] = output["answer"]
            seal = call(
                "report.seal",
                "report-seal",
                "v1",
                dict(
                    schema="report-seal.v1",
                    report=report,
                    build=dict(buildId="local-timeline-formulation", runtime="node24", dirty=True),
                ),
                [report],
            )
            write(run / "frozen.json", ipc("frozen", report=report)["frozen"])
            write(run / "results.json", dict(report=report, answers=answers, seal=seal))
            public = dict(
                scope="Independent native KS K01 source-fidelity review, versioned public captures, no graph dispatch",
                sources={
                    k: {f: m[f] for f in ("url", "sourceSha256", "textSha256", "at", "parser")}
                    for k, (m, t) in sources.items()
                },
                locations="Unicode code points in normalized rendition, half-open",
                **summarize(run, claims, locators),
            )
            if prior:
                if not re.fullmatch(r"timeline-[0-9a-f-]{36}", prior):
                    raise ValueError("Unexpected prior run")
                _, old_claims, old_locs = load_inputs(False)
                public["initialNarrowExcerpt"] = summarize(COMPONENT / prior, old_claims, old_locs)
            record_usage(public)
            write((run if original_excerpt else HERE) / "ks-formulation-judgment.json", public)
            print(json.dumps({c["id"]: c["judgment"]["verdict"] for c in public["claims"]}), flush=True)
        finally:
            if host.poll() is None:
                try:
                    ipc("stop")
                finally:
                    host.stdin.close()
            host.wait(timeout=20)


def record_usage(public):
    runs = [public] + ([public["initialNarrowExcerpt"]] if "initialNarrowExcerpt" in public else [])
    roles = [usage for run in runs for usage in run["roleUsage"].values()]
    public["formulationUsage"] = dict(
        providerCalls=sum(u["providerCalls"] for u in roles), tokens=sum(u["tokens"] for u in roles),
        estimatedUsd=round(sum(u["estimatedUsd"] for u in roles), 6),
        basis="Reported usage at direct model list prices. Scope includes each formulation pass recorded here.",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs-only", action="store_true")
    parser.add_argument(
        "--original-excerpt",
        action="store_true",
        help="Use the original study-product line without its section heading",
    )
    parser.add_argument(
        "--prior-run", help="Optional local first-pass run directory name for a paired result"
    )
    args = parser.parse_args()
    main(args.inputs_only, args.original_excerpt, args.prior_run)
