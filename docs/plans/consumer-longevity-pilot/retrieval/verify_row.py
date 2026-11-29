"""Run isolated authenticated KS K01 source-report observations and seal. This script never requests graph dispatch."""

import datetime
import hashlib
import json
import os
import re
import subprocess
import urllib.request
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
BKS, KS = HERE.parents[3], HERE.parents[5] / "platform/agent-knowledge-services"
PILOT = BKS / ".scratch/consumer-longevity-pilot"
COMPONENT = PILOT / "verification-component"


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf8")


def generate(role, req, run):
    model = "gpt-6.1-sol"
    # Both models get precisely the role-isolated service context and its own published prompt/schema.
    body = dict(
        model=model,
        input=json.dumps(req["context"], ensure_ascii=False),
        instructions=req["prompt"],
        store=False,
        reasoning={"effort": "low"},
        max_output_tokens=3200,
        text=dict(format=dict(type="json_schema", name="evaluation", strict=True, schema=req["json_schema"])),
    )
    if len(json.dumps(body).encode()) > 50_000:
        raise ValueError("evaluator input exceeds reservation")
    request = urllib.request.Request(
        "https://api.openai.com/v1/responses",
        data=json.dumps(body).encode(),
        headers={
            "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"],
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        resp = json.load(response)
    write(run / (role + "-provider.json"), resp)
    raw = next(b["text"] for o in resp["output"] for b in o.get("content", []) if b["type"] == "output_text")
    u = resp["usage"]
    cached = u.get("input_tokens_details", {}).get("cached_tokens", 0)
    cost = ((u["input_tokens"] - cached) * 2 + cached * 0.1 + u["output_tokens"] * 10) / 1_000_000
    print(role, "tokens", u["total_tokens"], "estimated USD", cost, flush=True)
    return dict(
        model=model,
        answer=json.loads(raw),
        rawResponse=raw,
        usage=dict(providerCalls=1, tokens=u["total_tokens"], costUsd=f"{cost:.6f}"),
    )


def main():
    run = COMPONENT / str(uuid.uuid4())
    run.mkdir(parents=True)
    origin = dict(
        kind="standalone",
        installationId=str(uuid.uuid4()),
        applicationId="biotech",
        tenantId=str(uuid.uuid4()),
        issuer="mission-control",
        subject="local-longevity-pilot",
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
    with (run / "host.stderr").open("w", encoding="utf8") as err:
        child = subprocess.Popen(
            [
                "node",
                "node_modules/tsx/dist/cli.mjs",
                "apps/verification-executor/src/knowledge-operation/tests/qualia-fixture-host.ts",
                str(run / "config.json"),
            ],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=err,
            cwd=KS,
            env=env,
            encoding="utf8",
        )

        def receive():
            while line := child.stdout.readline():
                if line.startswith("{"):
                    return json.loads(line)
            raise RuntimeError("host exited; inspect local stderr in " + str(run))

        def ipc(action, **kwargs):
            child.stdin.write(json.dumps(dict(action=action, **kwargs)) + "\n")
            child.stdin.flush()
            result = receive()
            if "error" in result:
                raise ValueError(str(result["error"])[:700])
            return result

        def call(op, name, version, payload, upstream=None):
            return ipc(
                "call",
                request=dict(
                    actor="producer",
                    operation=op,
                    nativeContract=dict(name=name, version=version),
                    payload=payload,
                    requestId="longevity:" + op,
                    upstream=upstream or [],
                ),
            )["result"]

        try:
            ready = receive()
            if not ready.get("ready"):
                raise RuntimeError("local host unavailable")
            proof = json.loads((HERE.parent / "document-proof.json").read_text())
            full = (PILOT / "DXR04" / (proof["textVersionHash"] + ".md")).read_bytes()
            if hashlib.sha256(full).hexdigest() != proof["textVersionHash"]:
                raise ValueError("changed capture")
            text = full.decode()
            quote = re.search(
                r"Function HbA1c:(?:(?!</tr>).)*?" + re.escape(proof["locatorWitness"]["quote"]), text, re.S
            )[0]
            url = proof["source"]
            ipc("capture", sourceUrl=url, text=text, title="Archived public TruAge sample report")
            statement = "TruDiagnostic lists berberine as an option in the HbA1c recommendation row of its sample report."
            challenge = (
                "For consumers receiving this test report, using berberine improves clinical outcomes."
            )
            claims = [
                dict(
                    id=id,
                    statement=claim,
                    sourceUrl=url,
                    quote=quote,
                    qualifiers=dict(negation=False, causalClaim=causal),
                )
                for id, claim, causal in [
                    ("attribution", statement, "none"),
                    ("negative-control", challenge, "causal"),
                ]
            ]
            registration = ipc(
                "prepare_report",
                input=dict(
                    id="truage-row-eval",
                    title="Source attribution and unsupported clinical challenge",
                    summary="Assess two candidate propositions against one vendor sample report.",
                    claims=claims,
                    limitations=[
                        "A public sample is the only evidence under review. The second proposition is a deliberate clinical-utility challenge."
                    ],
                ),
            )["registration"]
            report = call("report.register", "research-report", "v2", registration)["nativeReceiptRef"]
            outcomes = {}
            for role in ("judge", "auditor"):
                req = ipc("eval_request", role=role, report=report)
                result = generate(role, req, run)
                accepted = ipc("eval_submit", role=role, report=report, **result)
                clean = {"model": result["model"], "usage": result["usage"], "operation": accepted["result"]}
                if role == "judge":
                    clean["judgments"] = result["answer"]["judgments"]
                outcomes[role] = clean
            seal = call(
                "report.seal",
                "report-seal",
                "v1",
                dict(
                    schema="report-seal.v1",
                    report=report,
                    build=dict(buildId="local-consumer-pilot", runtime="node24", dirty=True),
                ),
                [report],
            )
            frozen = ipc("frozen", report=report)["frozen"]
            write(run / "frozen.json", frozen)
            write(run / "results.json", dict(report=report, outcomes=outcomes, seal=seal))
            # Public trace carries stable associations and the judge's actual verdicts.
            public = dict(
                ksOperations=["report.register", "knowledge.read", "report.observe", "report.seal"],
                report={"digest": report["digest"]},
                source=proof["source"],
                textVersionHash=proof["textVersionHash"],
                supportingSpan=dict(
                    page=16, row="HbA1c", start=text.index(quote), end=text.index(quote) + len(quote)
                ),
                claims=[dict(id=x["id"], statement=x["statement"]) for x in claims],
                judge=outcomes["judge"]["judgments"],
                roleUsage={k: v["usage"] for k, v in outcomes.items()},
                seal={"head": seal["head"], "observations": seal["observations"]},
            )
            write(HERE / "ks-source-judgment.json", public)
            (COMPONENT / "last-verified-run.txt").write_text(run.name, encoding="ascii")
            print("KS result", run.name, list(seal), flush=True)
        finally:
            if child.poll() is None:
                try:
                    ipc("stop")
                finally:
                    child.stdin.close()
            child.wait(timeout=20)


if __name__ == "__main__":
    main()
