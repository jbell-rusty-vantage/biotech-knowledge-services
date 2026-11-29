"""Recover the repeated vendor recommendation from a second extraction of the identical PDF."""

import json
import unicodedata

import pymupdf

from evidence import Bridge, HERE, Index, PILOT, QUOTE, RUN, brief, dump, sha


def main():
    original = json.loads((HERE.parent / "document-proof.json").read_bytes())
    source = (PILOT / "DXR04/source.pdf").read_bytes()
    assert sha(source) == original["sourceSha256"]
    with pymupdf.open(stream=source) as pdf:
        pages = [" ".join(unicodedata.normalize("NFC", p.get_text()).split()).replace("• ", "") for p in pdf]
    full = "\n".join(pages)
    version = sha(full.encode())
    assert version != original["textVersionHash"]
    assert [i + 1 for i, p in enumerate(pages) if QUOTE in p] == [15, 16]
    rows = []
    for page, label in [(15, "Fasting Glucose"), (16, "HbA1c")]:
        text = pages[page - 1]
        end = text.index(QUOTE) + len(QUOTE)
        start = text.lower().rfind(label.lower(), 0, end)
        assert 0 <= start < end
        offset = sum(len(t) + 1 for t in pages[: page - 1])
        loc = dict(
            snapshotHash=sha(source),
            textVersionHash=version,
            page=page,
            row=label,
            chunkerVersion="target-table-row-to-recommendation/v1",
            start=offset + start,
            end=offset + end,
            quoteStart=offset + end - len(QUOTE),
            quoteEnd=offset + end,
        )
        rows.append(dict(id=f"native-row-{page}", text=text[start:end], locator=loc))
    assert all(full[r["locator"]["start"] : r["locator"]["end"]] == r["text"] for r in rows)
    bridge = Bridge()
    try:
        values = [(r["id"], r["text"]) for r in rows]
        embeds = bridge.embed(values)
        replay = bridge.embed(values)
        q = "Which HbA1c row lists berberine?"
        query = bridge.embed([("query", q)])
        rankings = Index(rows, embeds["items"]).rank(q, query["items"][0]["embedding"])
        assert all(r[0] == "native-row-16" for r in rankings.values())
        assert replay["usageTokens"] == 0 and all(i["cached"] for i in replay["items"])
        dump(RUN / "native-table-rows.json", dict(rows=rows, textHash=version))
        (RUN / ("native-" + version + ".txt")).write_bytes(full.encode())
        dump(
            HERE / "reextraction-result.json",
            dict(
                sourceSha256=sha(source),
                originalTextHash=original["textVersionHash"],
                newTextHash=version,
                extractor="PyMuPDF " + pymupdf.VersionBind,
                normalization="NFC, whitespace folded per page, bullet marks removed; LF page joins",
                offsets="Unicode code points",
                comparisonScope="two source rows containing the same recommendation",
                locators=[r["locator"] for r in rows],
                shortQuoteMatches=full.count(QUOTE),
                query=q,
                rankings=rankings,
                receipts=[brief(x) for x in (embeds, replay, query)],
                graphState="alternative extraction staged locally",
            ),
        )
        print(
            "native rows rechecked", rankings, "provider tokens", embeds["usageTokens"] + query["usageTokens"]
        )
    finally:
        bridge.close()


if __name__ == "__main__":
    main()
