"""Audience-oriented site navigation; no network or live data required."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    "k12-pathways": ("college-guidance.html#education-pathways", "schools.html"),
    "college-university": ("college-guidance.html", "college-guidance.html#education-pathways"),
    "graduate-professional": ("graduate-planner.html", "graduate-planner.html#planning-products"),
    "career-talent": ("career-development.html", "career-development.html#professional-pathways"),
    "creative-pathways": ("creative-production.html", "creative-production.html#professional-pathways"),
    "institutions-industry": ("innovation-consulting.html", "innovation-consulting.html#talent-needs"),
    "lifelong-development": ("playing-field.html",),
}
CONTEXT = {
    "college-guidance.html": "college-university",
    "graduate-planner.html": "graduate-professional",
    "career-development.html": "career-talent",
    "creative-production.html": "creative-pathways",
    "innovation-consulting.html": "institutions-industry",
}

class Document(HTMLParser):
    def __init__(self,text):
        super().__init__()
        self.ids=[]
        self.links=[]
        self.feed(text)
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag=="a":
            self.links.append(attrs.get("href"))

def read(name):
    return (ROOT/name).read_text(encoding="utf8")

class DirectoryTests(unittest.TestCase):
    def test_home_has_audience_entries_and_prominent_poster(self):
        home=read("index.html")
        hero=home.split('<header class="hero audience-hero">',1)[1].split("</header>",1)[0]
        self.assertEqual(Document(hero).links, ["media-center.html","https://drstevenleeberman.substack.com/","media-center.html#membership","giving-center.html","#kids","#teens","#families-schools","schools.html","#college-university","#graduate-professional","#career-talent","#institutions-industry","#lifelong-development","#architecture-services"])
        for link in Document(hero).links:
            if link == "https://drstevenleeberman.substack.com/":
                continue
            path, _, anchor = link.partition("#")
            if path:
                self.assertTrue((ROOT/path).is_file(),link)
            if anchor:
                self.assertIn(anchor,Document(read(path) if path else home).ids,link)
        for image in ("finger-lakes-gorge.webp","finger-lakes-cascade.webp"):
            self.assertIn(image,hero)
            self.assertTrue((ROOT/image).is_file())
        self.assertIn('aria-label="Explore DIGIVATIONS by audience"',hero)
        self.assertEqual(hero.count('class="audience-card '),8)
        self.assertIn("<strong>Youth</strong>",hero)
        self.assertIn("<h3>Youth · Ages 9–14</h3>",home)
        self.assertNotIn("<strong>Kids</strong>",hero)
        self.assertIn("Ages 9–14",hero)
        self.assertIn("Ages 13–18",hero)
        self.assertIn("Youth enquiries and registration are handled through parents",home)
        self.assertNotIn("<video",hero)
        self.assertIn("repeat(2,minmax(0,1fr))",read("site.css"))
        self.assertLess(home.index('class="poster"'),home.index('id="architecture-services"'))
        self.assertIn("summer-2027-approved-full.png",home)
        self.assertIn("https://digivationsacademiesandcamps.org",home)
        self.assertLess(home.index('id="families-schools"'),home.index('id="architecture-services"'))
        self.assertLess(home.index('id="architecture-services"'),home.index('id="media-resources"'))

    def test_engagement_first_screen_and_top_navigation(self):
        home=read("index.html")
        self.assertLess(home.index('class="engagement-nav"'),home.index('class="audience-directory"'))
        for name in ("index.html","media-center.html","giving-center.html"):
            nav=read(name).split('<nav class="topnav',1)[1].split('</nav>',1)[0]
            links=Document(nav).links
            self.assertEqual(links[1:5],["index.html","media-center.html","media-center.html#membership","giving-center.html"])
        engagement=home.split('<nav class="engagement-nav"',1)[1].split('</nav>',1)[0]
        for label in ("Media &amp; Publications","Read our Substack","Become a Member","Support Our Mission"):
            self.assertIn(label,engagement)
        self.assertNotIn("buy.stripe.com",engagement)
        self.assertNotIn("givebutter.com",engagement)
        self.assertIn("grid-template-columns:repeat(2,minmax(0,1fr))",read("site.css"))

    def test_shared_audience_categories_and_direct_destinations(self):
        for name in ("index.html","communities.html"):
            page=read(name)
            parsed=Document(page)
            self.assertEqual(len(parsed.ids),len(set(parsed.ids)))
            for category,links in CATEGORIES.items():
                card=re.search(r'<article[^>]*id="'+category+r'"[^>]*>(.*?)</article>',page,re.S)
                self.assertIsNotNone(card,(name,category))
                for link in links:
                    self.assertIn(link,Document(card[1]).links)

    def test_detail_pages_return_to_correct_service_category(self):
        for page,category in CONTEXT.items():
            links=Document(read(page)).links
            self.assertIn("communities.html#services",links)
            self.assertIn("communities.html#"+category,links)

    def test_family_programs_and_media_giving_are_separate(self):
        home=read("index.html")
        families=home.split('id="families-schools"',1)[1].split('id="architecture-services"',1)[0]
        for link in ("institute.html","schools.html","academies-and-camps.html","xgens.html"):
            self.assertIn(link,Document(families).links)
        self.assertNotIn("graduate-planner.html",Document(families).links)
        utility=home.split('id="media-resources"',1)[1]
        self.assertIn("media-center.html",Document(utility).links)
        self.assertIn("giving-center.html",Document(utility).links)

if __name__=="__main__":
    unittest.main()
