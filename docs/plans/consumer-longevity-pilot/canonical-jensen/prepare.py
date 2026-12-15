"""Build the scoped intent by reopening the reviewed Jensen article and registration."""
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SCRATCH = ROOT / ".scratch/canonical-jensen"
FIXTURE = json.loads((HERE.parent / "trial-inspection/graph-design-2026-12-02/jensen.json").read_bytes())
PIN = json.loads((ROOT / "schema/pinned/PIN.json").read_bytes())


def digest(data):
    return "sha256:" + hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


def article_locator(article, fixture_key, ref, prefix=None, suffix=None, panel=None):
    path = FIXTURE["locators"][fixture_key]["path"]
    enclosing = "".join(article.find(path).itertext())
    start = enclosing.index(prefix) if prefix else 0
    end = enclosing.index(suffix, start) + len(suffix) if suffix else len(enclosing)
    exact = enclosing[start:end]
    assert exact and enclosing.count(exact) == 1
    selector = {"basis": "jats-element-text/v1", "type": "TextQuoteSelector", "xpath": path,
                "exact": exact, "elementStart": start, "elementEnd": end}
    if panel:
        selector.update(panel=panel, figureId="F" + panel[:-1],
                        url=f"https://pmc.ncbi.nlm.nih.gov/articles/PMC9675477/#F{panel[:-1]}")
    return dict(ref=ref, selectorKind="TEXT_QUOTE", selector=selector, exact=exact)


def main():
    workspace = json.loads((ROOT / "workspace/manifest.json").read_bytes())
    assert workspace["release"]["schemaReleaseDigest"] == PIN["schemaReleaseDigest"], "Regenerate the workspace for the pin"
    assert PIN["schemaReleaseDigest"] == FIXTURE["release"] or (
        PIN["releaseId"] == "biotech-schema-v2.4.0"
        and json.loads((ROOT / "schema/pinned/release/compatibility.json").read_bytes())["parentRelease"]["schemaReleaseDigest"] == FIXTURE["release"]
    ), "Review fixture compatibility for this release"
    capture_dirs = sorted((ROOT / ".scratch/trial-inspection").glob("NCT03754842-*"))
    captures = {}
    sources = []
    for key in ("article", "registry"):
        asset = FIXTURE["assets"][key]
        for folder in capture_dirs:
            path = folder / asset["file"]
            if path.is_file() and digest(path.read_bytes()) == "sha256:" + asset["sha256"]:
                captures[key] = path.read_bytes()
                break
        else:
            raise ValueError(f"Missing source capture for {key}: {asset['sha256']}")
        sources.append(dict(ref=key, source=dict(canonicalUri=asset["uri"], sourceKind="API"),
                            snapshot=dict(contentHash=digest(captures[key]), contentHashBasis="RAW_BYTES",
                                          observedAt=asset["capturedAt"], retrievedAt=asset["capturedAt"],
                                          captureCompleteness="COMPLETE"), locators=[]))
    article = ET.fromstring(captures["article"])
    registry = json.loads(captures["registry"])["protocolSection"]
    nct = registry["identificationModule"]["nctId"]
    assert nct == "NCT03754842"
    locs = sources[0]["locators"]
    locs.extend([article_locator(article, "dose", "dose", "Participants received", "matched placebo."),
                 article_locator(article, "chemistry", "panel3a", "NRPT supplementation significantly", "(Figure 3A).", "3A"),
                 article_locator(article, "chemistry", "panel3b", "In skeletal muscle,", "(Figure 3B).", "3B"),
                 article_locator(article, "function", "panel4d", "Functional recovery,", "(Figure 4D).", "4D")])
    id_element = article.find(".//article-meta/article-id[@pub-id-type='doi']")
    doi = id_element.text
    assert doi == FIXTURE["articleIds"]["doi"]
    locs.append(dict(ref="doi", selectorKind="TEXT_QUOTE", exact=doi,
                     selector=dict(basis="jats-element-text/v1", type="TextQuoteSelector",
                                   xpath=".//article-meta/article-id[@pub-id-type='doi']", exact=doi)))
    registry_locs = sources[1]["locators"]
    def regloc(ref, ptr, value):
        registry_locs.append(dict(ref=ref, selectorKind="JSON_POINTER",
                                  selector=dict(basis="raw-json/v1", pointer="/protocolSection/" + ptr),
                                  exact=value))
        return ref
    regloc("reg-id", "identificationModule/nctId", nct)
    strength = registry["outcomesModule"]["secondaryOutcomes"]
    index = next(i for i, x in enumerate(strength) if x["measure"] == "Muscle strength")
    regloc("reg-strength", f"outcomesModule/secondaryOutcomes/{index}/measure", strength[index]["measure"])
    subjects = []
    proposals = []
    def node(ref, typ, name, segment, **props):
        subjects.append(dict(ref=ref, mode="new", nodeType=typ, name=name, uidSegment=segment,
                             onMatch="fail", properties=props))
        return ref
    def structural(kind, a, b):
        proposals.append(dict(proposalId=f"{a}-{b}", kind="edge.structural", relationshipType=kind, fromRef=a, toRef=b))
    def asserted(kind, a, b, evidence, speaker="pub"):
        proposals.append(dict(proposalId=f"{a}-{b}", kind="edge.assert", relationshipType=kind, fromRef=a, toRef=b,
                              asserterRef=speaker, evidence=evidence,
                              assertion=dict(speechAct="STATES", basisKind="DIRECT_MEASUREMENT", validity={})))
    def identifier(ref, scheme, issuer, value, loc, speaker):
        proposals.append(dict(proposalId=f"id-{ref}-{scheme.lower()}", kind="identifier.attach", subjectRef=ref,
                              identifier=dict(scheme=scheme, issuer=issuer, value=value), evidence=[loc], asserterRef=speaker))
    product = node("product", "Product", "Basis", "elysium-basis", productKind="DIETARY_SUPPLEMENT", marketedName="Basis")
    variant = node("variant", "ProductVariant", "Basis as administered in NCT03754842", "basis-nct03754842")
    study = node("study", "Study", nct, "nct03754842", studyKind="INTERVENTIONAL_RANDOMIZED")
    pub = node("pub", "Publication", "".join(article.find(".//article-meta/title-group/article-title").itertext()),
               "pmid-35998039", publicationKind="ARTICLE")
    sponsor = registry["sponsorCollaboratorsModule"]
    assert sponsor["responsibleParty"]["type"] == "SPONSOR"
    registry_org = node("registry-agent", "Organization", sponsor["leadSponsor"]["name"], "university-of-aarhus",
                        entityKind="LEGAL_ENTITY")
    reg = node("record", "RegistrationVersion", nct + " observed registration updated 2020-11-05", "nct03754842-20201105",
               registry="CTGOV", registrationId=nct, populatingMode="OBSERVED",
               payloadHash=digest(json.dumps(registry, ensure_ascii=False, sort_keys=True, separators=(",", ":"))))
    outcome = node("strength", "OutcomeDefinition", "Registered quadriceps maximal voluntary contraction", "nct03754842-strength-20201105",
                   outcomeKey="quadriceps-mvc", priority="SECONDARY", measureKind="PERFORMANCE_OUTCOME")
    identifier(study,"NCT","ClinicalTrials.gov",nct,"reg-id",registry_org)
    identifier(pub,"DOI","doi.org",doi,"doi",pub)
    structural("HAS_VARIANT", product, variant)
    structural("HAS_OUTCOME", study, outcome)
    asserted("HAS_REGISTRATION_VERSION", study, reg, ["reg-id"], registry_org)
    asserted("STATED_IN", outcome, reg, ["reg-strength"], registry_org)
    asserted("REPORTS_ON", pub, study, ["dose", *[dict(locator=k,role="CONTEXT") for k in ("panel3a","panel3b","panel4d")]])
    dose = locs[0]["exact"]
    for ref, label, arm_type, component_role, material in [
            ("nrpt","NRPT","EXPERIMENTAL","ACTIVE","NRPT (NR, 500 mg; PT, 100 mg) (Basis, Elysium Health)"),
            ("placebo","Matched placebo","PLACEBO_COMPARATOR","PLACEBO","matched placebo")]:
        arm = node(ref, "StudyArm", label, nct.lower() + "-" + ref, armType=arm_type, armKey=ref, payloadHash=digest(ref + dose))
        component = node(ref + "-material", "InterventionComponent", label + " as administered in Jensen",
                         nct.lower() + "-" + ref, componentRole=component_role, materialTextVerbatim=material,
                         route="ORAL", verbatimDoseText=dose, payloadHash=digest(material + dose))
        structural("HAS_ARM", study, arm)
        structural("HAS_COMPONENT", arm, component)
        asserted("STATED_IN", arm, pub, ["dose"])
        if ref == "nrpt":
            asserted("ADMINISTERS", component, variant, ["dose"])
    intent = dict(schemaVersion="biotech-knowledge-intent.v2",intentId="canonical-jensen-fixture-v1",
                  context=dict(actor=dict(kind="agent",id="codex-jensen-local"),run=dict(system="codex-harness",runId="canonical-jensen-fixture-v1"),
                               activityKind="INGESTION"),
                  pins=dict(schemaReleaseDigest=PIN["schemaReleaseDigest"],policyVersion="bks-admission-policy/v1",
                            workspaceFingerprint=workspace["workspaceFingerprint"]),
                  basis=dict(creationOnly=dict(reason="First inspected Jensen fixture in a dedicated release-installed local graph.")),
                  defaults=dict(privacyClass="PUBLIC"),sources=sources,subjects=subjects,proposals=proposals)
    SCRATCH.mkdir(parents=True,exist_ok=True)
    target = SCRATCH / "intent.json"
    if (SCRATCH / "submitted.json").exists():
        original = target.read_bytes()
        custody = json.loads((SCRATCH / "submitted.json").read_bytes())
        assert hashlib.sha256(original).hexdigest() == custody["inputHash"], "Original submission bytes changed"
        captured = json.loads(original)
        intent["pins"] = captured["pins"]
        assert captured == intent, "Source reconstruction differs from original submission"
    else:
        target.write_text(json.dumps(intent, ensure_ascii=False, indent=2),encoding="utf8")
    print(f"{len(subjects)} subjects and {len(proposals)} proposals from two verified captures.")


if __name__ == "__main__":
    main()
