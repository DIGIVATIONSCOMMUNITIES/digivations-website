import os
import runpy
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
BUILD_TARGETS = [
    "index.html",
    "communities.html",
    "college-guidance.html",
    "graduate-planner.html",
    "career-development.html",
    "innovation-consulting.html",
    "creative-production.html",
    "sitemap.xml",
    "robots.txt",
]
SERVICE_PAGES = [
    "college-guidance.html",
    "graduate-planner.html",
    "career-development.html",
    "innovation-consulting.html",
    "creative-production.html",
]
NAVIGATION = [
    "index.html",
    "discovery/",
    "institute.html",
    "academies-and-camps.html",
    "xgens.html",
    "communities.html",
    "playing-field.html",
    "schools.html",
    "about.html",
]
OLD_LINKS_TO_PRESERVE = [
    "https://digivationsacademiesandcamps.org",
    "https://digivationscommunities.org",
]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.descriptions = []
        self.canonicals = []
        self.navigation = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.add(attributes["id"])
        if tag == "a" and "href" in attributes:
            self.links.append(attributes["href"])
            if attributes.get("class") == "n":
                self.navigation.append(attributes["href"])
        if tag == "meta" and attributes.get("name") == "description":
            self.descriptions.append(attributes.get("content", ""))
        if tag == "link" and attributes.get("rel") == "canonical":
            self.canonicals.append(attributes.get("href", ""))


class PublicServicesBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.output = Path(cls.temp.name)
        (cls.output / "xgens.html").write_text("leave unrelated generated output alone")
        with patch.dict(os.environ, {"DIGI_BUILD_ONLY": ",".join(BUILD_TARGETS)}):
            previous = Path.cwd()
            try:
                os.chdir(cls.output)
                runpy.run_path(str(ROOT / "build.py"))
            finally:
                os.chdir(previous)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def parse(self, path):
        parser = PageParser()
        parser.feed(path.read_text(encoding="utf-8"))
        return parser

    def test_build_writes_new_pages_and_leaves_other_outputs_untouched(self):
        for path in ["index.html", "communities.html", *SERVICE_PAGES, "sitemap.xml", "robots.txt"]:
            with self.subTest(path=path):
                self.assertTrue((self.output / path).is_file())
                self.assertEqual((self.output / path).read_bytes(), (ROOT / path).read_bytes())
        self.assertEqual(
            (self.output / "xgens.html").read_text(),
            "leave unrelated generated output alone",
        )

    def test_service_pages_have_metadata_and_keep_original_site_navigation(self):
        for name in SERVICE_PAGES:
            with self.subTest(page=name):
                parser = self.parse(self.output / name)
                self.assertTrue(parser.descriptions)
                self.assertTrue(parser.descriptions[0])
                self.assertEqual(parser.navigation, NAVIGATION)
                self.assertEqual(parser.canonicals, [f"https://digivationsacademies.org/{name}"])

    def test_pillars_are_rendered_on_community_and_service_pages(self):
        names = ["communities.html", "college-guidance.html", "career-development.html",
                 "innovation-consulting.html", "creative-production.html"]
        for name in names:
            with self.subTest(page=name):
                contents = (self.output / name).read_text(encoding="utf-8")
                self.assertNotIn("{PILLARS}", contents)
                for pillar in ("STEM", "ARTS", "HUMANITIES", "KINESTHETICS"):
                    self.assertIn(f'<span class="pill">{pillar}</span>', contents)

    def test_generated_service_links_resolve(self):
        names = ["index.html", "communities.html", *SERVICE_PAGES]
        for name in names:
            page = self.output / name
            parser = self.parse(page)
            for link in parser.links:
                parts = urlsplit(link)
                if parts.scheme or parts.netloc:
                    continue
                target = unquote(parts.path)
                if not target:
                    destination = page
                else:
                    destination = (page.parent / target).resolve()
                    if not destination.exists():
                        destination = (ROOT / target).resolve()
                with self.subTest(page=name, link=link):
                    self.assertTrue(destination.exists(), f"Unresolved link: {link}")
                    if parts.fragment and destination.suffix == ".html":
                        target_parser = self.parse(destination)
                        self.assertIn(unquote(parts.fragment), target_parser.ids)

    def test_existing_domain_and_camp_and_communities_links_remain(self):
        self.assertEqual((ROOT / "CNAME").read_text().strip(), "digivationsacademies.org")
        home = self.parse(self.output / "index.html")
        communities = self.parse(self.output / "communities.html")
        for link in OLD_LINKS_TO_PRESERVE:
            with self.subTest(link=link):
                self.assertIn(link, home.links)
                self.assertIn(link, communities.links)
        for page in SERVICE_PAGES:
            self.assertIn(f"https://digivationsacademiesandcamps.org", home.links)
        expected_targets = [*SERVICE_PAGES]
        for target in expected_targets:
            with self.subTest(target=target):
                self.assertIn(target, home.links + communities.links)

    def test_planner_is_local_and_warns_about_deadline_verification(self):
        planner_html = self.output / "graduate-planner.html"
        parser = self.parse(planner_html)
        contents = planner_html.read_text(encoding="utf-8")
        script = (ROOT / "application-planner.js").read_text(encoding="utf-8")
        self.assertIn("application-planner.js", contents)
        self.assertIn("nothing is prefilled", contents.lower())
        self.assertIn("verify every requirement and deadline", contents.lower())
        self.assertIn("closing or reloading this page erases your plan unless you export", contents.lower())
        self.assertIn("subject=Graduate%20and%20professional%20planning%20inquiry", contents)
        self.assertNotIn("data-digi-form", contents)
        for forbidden in ("fetch(", "XMLHttpRequest", "localStorage", "sessionStorage", "indexedDB", "sendBeacon"):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, script)
        self.assertNotIn("fetch(", contents)
        self.assertIn("export-plan", parser.ids)
        self.assertIn("application-form", parser.ids)

    def test_communities_form_retains_existing_submit_label(self):
        contents = (self.output / "communities.html").read_text(encoding="utf-8")
        self.assertIn('data-digi-form="Communities"', contents)
        self.assertIn('type="submit">Send my information</button>', contents)
        self.assertIn('src="forms.js"', contents)

    def test_donations_are_not_offered_as_payment_for_services(self):
        community_html = (self.output / "communities.html").read_text(encoding="utf-8").lower()
        self.assertIn("that proposal is not an active offer", community_html)
        self.assertIn("donations do not pay tuition or commercial fees", community_html)
        self.assertIn("no donation link is configured", community_html)

    def test_sitemap_and_robots_cover_new_service_pages(self):
        sitemap = (self.output / "sitemap.xml").read_text(encoding="utf-8")
        robots = (self.output / "robots.txt").read_text(encoding="utf-8")
        for page in ["communities.html", *SERVICE_PAGES]:
            with self.subTest(page=page):
                self.assertIn(f"https://digivationsacademies.org/{page}", sitemap)
        self.assertIn("https://digivationsacademies.org/sitemap.xml", robots)


if __name__ == "__main__":
    unittest.main()
