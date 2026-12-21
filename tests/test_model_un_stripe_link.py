"""Owner-approved, hosted Stripe subscription link. No provider calls."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import unittest

ROOT = Path(__file__).resolve().parents[1]
LINK = "https://buy.stripe.com/28E5kw7RN71ZaMWaGigfu00"

class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = []
        self.text = []
        self.forms = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            self.links.append(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag in ("form", "iframe"):
            self.forms.append(attrs)

    def handle_data(self, data):
        self.text.append(data)

class ModelUNStripeLinkTest(unittest.TestCase):
    def test_exact_link_and_price_frequency(self):
        doc = Document(ROOT / "xgens.html")
        links = [link for link in doc.links if urlsplit(link.get("href", "")).hostname == "buy.stripe.com"]
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0]["href"], LINK)
        self.assertEqual(links[0]["target"], "_blank")
        self.assertEqual(set(links[0]["rel"].split()), {"noopener", "noreferrer"})
        self.assertEqual(links[0]["data-metrics-event"], "payment_link_click")
        self.assertEqual(doc.ids.count("model-un-diplomacy-counseling"), 1)
        text = " ".join(doc.text)
        for label in ("$350 per month", "Recurring subscription until canceled",
                      "Model UN Diplomacy Counseling", "not a charitable donation",
                      "parents, guardians or authorized organizations"):
            self.assertIn(label, text)
        self.assertFalse(doc.forms)
        self.assertNotIn("acct_1UotLa3UVaskQM8A", (ROOT / "xgens.html").read_text())

    def test_link_is_not_used_for_donations_or_unrelated_services(self):
        for path in ROOT.rglob("*.html"):
            if path.name != "xgens.html":
                self.assertNotIn(LINK, path.read_text(encoding="utf-8"), str(path))

if __name__ == "__main__":
    unittest.main()
