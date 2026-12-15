"""Check the public GraphQL response against Jensen's original article, independently of the intent."""
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.request import ProxyHandler, build_opener

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE_URL = "http://127.0.0.1:7494"
HTTP = build_opener(ProxyHandler({}))


def get(path):
    with HTTP.open(BASE_URL + path, timeout=20) as response:
        return json.load(response)


def verify():
    pin = json.loads((ROOT / "schema/pinned/PIN.json").read_bytes())
    identity = get("/identity")
    assert identity["schemaReleaseDigest"] == pin["schemaReleaseDigest"]
    assert not identity["mutationRoot"] and not identity["subscriptionRoot"]
    assert all(identity["excludeDeprecatedFields"].values())
    fixture = json.loads((HERE.parent / "trial-inspection/graph-design-2026-12-02/jensen.json").read_bytes())
    asset = fixture["assets"]["article"]
    for path in (ROOT / ".scratch/trial-inspection").glob("NCT03754842-*/article.xml"):
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() == asset["sha256"]:
            break
    else:
        raise ValueError("Restore the inspected Jensen article with the SHA-256 recorded in jensen.json.")
    article = ET.fromstring(raw)
    result = get("/evidence")
    assert not result.get("errors"), result.get("errors")
    data = result["data"]
    formulations = data["jensenStudiedFormulation"]
    assert len(formulations) == 1 and "Basis" in formulations[0]["name"]
    arms = data["jensenArms"]
    assert {arm["armKey"] for arm in arms} == {"nrpt", "placebo"}
    methods = "".join(article.find(fixture["locators"]["dose"]["path"]).itertext())
    for arm in arms:
        assert arm["components"], arm["name"]
        for component in arm["components"]:
            dose_text = component["verbatimDoseText"]
            assert dose_text and dose_text in methods
    panels = []
    for locator in data["jensenPanelLocators"]:
        selector = json.loads(locator["selectorJson"])
        panel = selector["panel"]
        assert selector["figureId"] == "F" + panel[:-1]
        assert selector["basis"] == "jats-element-text/v1"
        assert len(locator["snapshot"]) == 1
        snapshot = locator["snapshot"][0]
        assert snapshot["contentHash"] == "sha256:" + asset["sha256"]
        assert len(snapshot["source"]) == 1 and snapshot["source"][0]["canonicalUri"] == asset["uri"]
        text = "".join(article.find(selector["xpath"]).itertext())
        excerpt = text[selector["elementStart"]:selector["elementEnd"]]
        assert excerpt and excerpt == locator["exact"] == selector["exact"]
        assert "Figure " + panel in excerpt
        assert article.find(".//fig[@id='" + selector["figureId"] + "']") is not None
        panels.append(panel)
    assert sorted(panels) == ["3A", "3B", "4D"], panels
    return {"release": pin["releaseId"], "study": fixture["study"]["id"],
            "studyFormulation": formulations[0]["name"], "armDosePassagesChecked": len(arms),
            "sourcePanelsChecked": sorted(panels), "articleSha256": asset["sha256"]}


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
