"""Offline tests for the additive static media/giving candidate."""
import os
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
NEW = ("media-center.html", "giving-center.html")
PROTECTED = ("institute.html", "academies-and-camps.html", "xgens.html",
             "schools.html", "about.html", "playing-field.html", "CNAME")
STEVEN = "https://stevenleeberman.org/"
SUBSTACK = "https://drstevenleeberman.substack.com/"
ANNE = "https://www.digivationsacademiesandcamps.org/innovativemusic.html"
FUNDS = ("Student Scholarship Fund", "Music & Creative Expression Fund",
         "Arts & Cultural Discovery Fund", "Humanities & Human Understanding Fund",
         "Science & Technology Innovation Fund", "Global Citizenship & Diplomacy Fund",
         "Kinesthetics & Experiential Learning Fund", "Architecture of Discovery™ Fund",
         "Educational Infrastructure Fund")

class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.tags, self.texts, self.scripts = [], [], [], [], []
        self.anchors = []
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append(tag)
        if tag == "script":
            self.scripts.append(attrs)
        if tag == "a":
            self.links.append(attrs.get("href", ""))
            self.anchors.append(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            assert attrs["href"] in ("site.css", "site.css?v=audience-20261221-youth", "site.css?v=media-membership-20261221")
    def handle_data(self, data):
        self.texts.append(data)

class MediaTests(unittest.TestCase):
    def build(self, directory, selection=None):
        env = dict(os.environ)
        env.pop("DIGI_BUILD_ONLY", None)
        env.pop("DIGI_REVIEW_MEDIA_NAV", None)
        if selection:
            env["DIGI_BUILD_ONLY"] = selection
        return subprocess.run([sys.executable, str(ROOT/"build.py")],
                              cwd=directory, env=env, capture_output=True, text=True)

    def test_default_generation_preserves_real_protected_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            for name in PROTECTED:
                (out/name).write_bytes((ROOT/name).read_bytes())
            result = self.build(out)
            self.assertEqual(result.returncode, 0, result.stderr)
            for name in PROTECTED:
                self.assertEqual((out/name).read_bytes(), (ROOT/name).read_bytes(), name)
            for name in (*NEW,"index.html","communities.html","career-development.html",
                         "creative-production.html","sitemap.xml","robots.txt"):
                self.assertEqual((out/name).read_bytes(), (ROOT/name).read_bytes(), name)

    def test_selective_generation_cannot_write_protected_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            self.assertEqual(self.build(out, "media-center.html").returncode, 0)
            self.assertEqual({p.name for p in out.iterdir()}, {"media-center.html"})
            self.assertNotEqual(self.build(out, "media-center.html,schools.html").returncode, 0)
            self.assertEqual({p.name for p in out.iterdir()}, {"media-center.html"})

    def test_platform_crosslinks(self):
        for name in ("index.html","media-center.html"):
            links = Document(ROOT/name).links
            self.assertIn(STEVEN, links)
            self.assertIn(ANNE, links)
        self.assertIn(STEVEN, Document(ROOT/"career-development.html").links)
        self.assertIn(ANNE, Document(ROOT/"creative-production.html").links)
        for name in ("index.html","communities.html"):
            for route in NEW:
                self.assertIn(route, Document(ROOT/name).links)

    def test_new_routes_local_links_and_fail_closed(self):
        for name in NEW:
            doc = Document(ROOT/name)
            self.assertEqual(len(doc.ids), len(set(doc.ids)))
            for tag in ("form","input","iframe","object","embed"):
                self.assertNotIn(tag,doc.tags)
            import hashlib
            version=hashlib.sha256((ROOT/"website-metrics.js").read_bytes()).hexdigest()[:16]
            self.assertEqual(doc.scripts,[{"src":f"/website-metrics.js?v={version}","data-endpoint":"https://digivations-aggregate-analytics.onrender.com/v1/event","defer":None}])
            for link in doc.links:
                parts=urlsplit(link)
                if parts.scheme:
                    self.assertIn(parts.scheme, ("https","mailto"))
                    if parts.netloc.lower().endswith("substack.com"):
                        self.assertEqual(name, "media-center.html")
                        self.assertEqual(link, SUBSTACK)
                    continue
                target=ROOT/unquote(parts.path) if parts.path else ROOT/name
                self.assertTrue(target.exists(),link)
                if parts.fragment:
                    self.assertIn(unquote(parts.fragment),Document(target).ids)
            for link in doc.links:
                self.assertNotEqual(urlsplit(link).netloc.lower(), "xgens.org")

    def test_fund_names_and_media_status(self):
        giving = " ".join(Document(ROOT/NEW[1]).texts)
        media = " ".join(Document(ROOT/NEW[0]).texts)
        for name in FUNDS:
            self.assertEqual(giving.count(name),1)
        self.assertIn("Fund designations and sponsorship arrangements are under review", giving)
        self.assertIn("paid subscription plans are in development",media)
        self.assertIn("Charitable giving is available",media)
        self.assertIn("No unpublished manuscripts",media)
        self.assertIn("not automatically charitable gifts",media)

    def test_hosted_paypal_and_disabled_givebutter(self):
        paypal = "https://www.paypal.com/donate/?hosted_button_id=563FQUEUKH598"
        for name in ("index.html", "giving-center.html"):
            doc = Document(ROOT/name)
            self.assertIn(paypal, doc.links)
            self.assertFalse(any("givebutter.com" in link for link in doc.links))
            self.assertEqual([a.get("data-metrics-event") for a in doc.anchors if a.get("href") == paypal], ["giving_link_click"])
        giving = (ROOT/"giving-center.html").read_text()
        self.assertIn("Collaborative · Empathetic · Resilient · Spirited · Wise", giving)
        self.assertIn("does not automatically confer benefits", giving)
        self.assertTrue((ROOT/"takoda-humanity-challenge.jpeg").is_file())
        media = (ROOT/"media-center.html").read_text()
        for phrase in ("$100/year", "$250/year", "$1,875/year", "$125 supporter option", "Not yet available"):
            self.assertIn(phrase, media)

    def test_substack_external_link_is_scoped_and_measured(self):
        home = Document(ROOT/"index.html")
        home_substack = [a for a in home.anchors if a.get("href") == SUBSTACK]
        self.assertEqual(len(home_substack),1)
        self.assertEqual(home_substack[0].get("data-metrics-event"),"newsletter_link_click")
        self.assertEqual(home_substack[0].get("rel"),"noreferrer")
        media = Document(ROOT/"media-center.html")
        anchors = [a for a in media.anchors if a.get("href") == SUBSTACK]
        self.assertEqual(len(anchors),1)
        self.assertEqual(anchors[0].get("data-metrics-event"), "newsletter_link_click")
        self.assertEqual(anchors[0].get("rel"), "noreferrer")
        self.assertNotIn(SUBSTACK, Document(ROOT/"giving-center.html").links)
        self.assertIn("Visit Dr. Steven Lee Berman on Substack", " ".join(media.texts))

    def test_organizational_email_contact(self):
        media = Document(ROOT/"media-center.html")
        self.assertIn("mailto:DIGIVATIONSCOMMUNITIES@gmail.com?subject=DIGIVATIONS%20newsletter%20interest", media.links)
        self.assertIn("mailto:DIGIVATIONSCOMMUNITIES@gmail.com?subject=DIGIVATIONS%20organizational%20media%20inquiry", media.links)
        self.assertIn("mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=DIGIVATIONS%20media%20guest%20or%20interview%20inquiry", media.links)
        self.assertIn("It does not subscribe you to a list or create a payment", " ".join(media.texts))
        self.assertNotIn("form", media.tags)
        self.assertFalse(any("DIGIVATIONSCOMMUNITIES@gmail.com" in link for link in Document(ROOT/"giving-center.html").links))

    def test_sitemap(self):
        urls={node.text for node in ElementTree.parse(ROOT/"sitemap.xml").iter()
              if node.tag.endswith("}loc")}
        for route in NEW:
            self.assertIn("https://digivationsacademies.org/"+route,urls)
