import unittest
from io import BytesIO
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from extract import (
    chapter_ranges,
    chunks,
    extract,
    mismatched_guest,
    read_feed,
    transcript_text,
)
from sync import download_url


class IntakeTests(unittest.TestCase):
    def test_public_html_transcript_and_malformed_upload_link(self):
        url = "https://daveasprey.com/wp-content/uploads/2025/10/episode.html"
        html = (
            "<body><p>Dave: [00:00:01] " + "spoken word " * 50 + "</p></body>"
        ).encode()
        self.assertEqual(transcript_text(html, "text/html", url)[0], "html")
        self.assertEqual(download_url("https://daveasp" + url), url)
        with self.assertRaises(ValueError):
            transcript_text(
                b"<html><body>Access denied</body></html>", "text/html", url
            )

    def test_page_feed_and_ranges(self):
        post = {
            "id": 100,
            "slug": "1450-example",
            "link": "https://daveasprey.com/1450-example/",
            "title": {"rendered": "1450. Example"},
            "date_gmt": "2026-10-29T00:00:00",
            "modified_gmt": "2026-10-30T00:00:00",
        }
        feed = read_feed(b"""<rss xmlns:i="itunes"><channel><item><title>Example : 1565</title>
            <link>https://daveasprey.com/1450-example/</link><pubDate>Thu, 29 Oct 2026 08:30:00 GMT</pubDate>
            <i:episode>1565</i:episode><i:duration>00:51:32</i:duration>
            <enclosure url="https://audio.example/show.mp3" length="12"/></item></channel></rss>""")
        html = """<main><h1>1450. Example</h1><div class="elementor-widget-text-editor">Summary.</div>
        <div class="elementor-widget-text-editor"><p>Full description.</p><p>Resources:</p>
        <ul><li><a href="https://guest.example/">Guest</a></li></ul></div>
        <a href="/uploads/show.docx">Download a transcript</a><div class="podcast-timestap-wrap">
        <p>00:00 – Trailer<br/>First description.</p><p>01:32 – Intro</p><p>Second description.</p>
        <p>45:50 – Wrap-Up</p><p>Final description.</p><p>Thank you to our sponsors!</p>
        <p>– Example Co | Use code SAVE10 at <a href="https://offer.example/deal">checkout</a>.</p>
        <div class="podcast-enjoy-the-show"><p>Follow us</p></div></div></main>"""
        record = extract(post, html, feed)
        self.assertEqual(record["episodeNumber"], 1450)
        self.assertEqual(record["extensions"]["daveasprey"]["feedEpisodeNumber"], 1565)
        self.assertEqual(
            [(c["startSeconds"], c["endSeconds"]) for c in record["chapters"]],
            [(0, 92), (92, 2750), (2750, 3092)],
        )
        self.assertEqual(record["chapters"][-1]["description"], "Final description.")
        self.assertEqual(record["sponsors"][0]["discountCode"], "SAVE10")
        self.assertIn(
            ("resource", "https://guest.example/"),
            [(l["rel"], l["url"]) for l in record["links"]],
        )
        self.assertEqual(
            record["media"]["transcript"]["url"],
            "https://daveasprey.com/uploads/show.docx",
        )

    def test_unknown_duration_and_invalid_boundary(self):
        for duration in (None, 89):
            chapters = [{"startSeconds": 90}]
            chapter_ranges(chapters, duration)
            self.assertIsNone(chapters[0]["endSeconds"])

    def test_wrong_publisher_attachment(self):
        record = {
            "slug": "1460-guest-two",
            "media": {
                "transcript": {
                    "url": "https://example.com/1459-Guest-One-Transcript.docx"
                }
            },
        }
        slugs = ["1458-guest-one", "1460-guest-two"]
        self.assertTrue(
            mismatched_guest(
                record, "Guest One - With Trailer\n\nThe full program", slugs
            )
        )
        record["slug"] = slugs[0]
        self.assertIsNone(mismatched_guest(record, "Guest One - With Trailer", slugs))

    def test_binary_transcript_and_chunk_offsets(self):
        doc = ET.Element("document")
        el = ET.SubElement(ET.SubElement(doc, "p"), "t")
        el.text = "Speaker: [00:00:10] " + "source " * 400 + "[00:01:32] Final words."
        buf = BytesIO()
        with ZipFile(buf, "w") as archive:
            archive.writestr("word/document.xml", ET.tostring(doc))
        fmt, text = transcript_text(buf.getvalue(), "application/octet-stream")
        self.assertEqual(fmt, "docx")
        parts = list(chunks(text, [{"startSeconds": 0}, {"startSeconds": 92}]))
        self.assertEqual(len(parts), 2)
        for part in parts:
            self.assertEqual(
                text[part["startOffset"] : part["endOffset"]], part["text"]
            )
        self.assertEqual(parts[-1]["mediaEndSeconds"], 92)
        self.assertEqual(
            download_url("https://drive.google.com/file/d/abc/view"),
            "https://drive.usercontent.google.com/download?export=download&id=abc",
        )


if __name__ == "__main__":
    unittest.main()
