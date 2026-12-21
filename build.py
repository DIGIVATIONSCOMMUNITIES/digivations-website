import os
import hashlib
from pathlib import Path
import importlib.util
_media_spec = importlib.util.spec_from_file_location("digi_media_giving", Path(__file__).resolve().with_name("media_giving.py"))
_media_module = importlib.util.module_from_spec(_media_spec)
_media_spec.loader.exec_module(_media_module)
_metrics_spec = importlib.util.spec_from_file_location("digi_aggregate_metrics", Path(__file__).resolve().with_name("activate_metrics.py"))
_metrics_module = importlib.util.module_from_spec(_metrics_spec)
_metrics_spec.loader.exec_module(_metrics_module)
_metrics_tag, _ = _metrics_module.script_tag()
page_specs = _media_module.page_specs
donation_ctas = _media_module.donation_ctas
STEVEN_SITE = _media_module.STEVEN_SITE
SOUNDQUEST_SITE = _media_module.SOUNDQUEST_SITE
SUBSTACK_SITE = _media_module.SUBSTACK_SITE

REQUESTED_PAGES = {
    item.strip() for item in os.environ.get("DIGI_BUILD_ONLY", "").split(",") if item.strip()
}
BASE_URL = "https://digivationsacademies.org"
CANONICAL_PAGES = {
    "index.html", "communities.html", "college-guidance.html", "graduate-planner.html",
    "career-development.html", "innovation-consulting.html", "creative-production.html",
    "media-center.html", "giving-center.html",
}
# Preserve the original independent HTML pages. Only the previously approved
# public-service generated outputs may be rebuilt in this review candidate.
PROTECTED_PAGES = frozenset({
    "institute.html", "academies-and-camps.html", "xgens.html",
    "schools.html", "about.html", "playing-field.html",
})
NORMAL_OUTPUTS = frozenset(CANONICAL_PAGES | {"sitemap.xml", "robots.txt"})
if REQUESTED_PAGES - NORMAL_OUTPUTS:
    raise ValueError("Unknown or protected build output; original pages are not generated")
BUILD_ONLY = REQUESTED_PAGES or NORMAL_OUTPUTS
# Preserve the previous preview-mode rejection; review routes are explicit static outputs.
if os.environ.get("DIGI_REVIEW_MEDIA_NAV"):
    raise ValueError("Unsupported legacy preview mode")
SITE_LINKS = '<p class="sites">Our other websites: <a href="https://digivationsxgens.org" target="_blank" rel="noopener">DIGIVATIONSXGENS.org</a> · <a href="https://digivationscommunities.org" target="_blank" rel="noopener">DIGIVATIONSCOMMUNITIES.org</a> · <a href="https://digivationsacademiesandcamps.org" target="_blank" rel="noopener">DIGIVATIONSACADEMIESANDCAMPS.org</a></p>'

NAV=[("index.html","Home"),("discovery/","Why DIGIVATIONS?"),("institute.html","Institute"),("academies-and-camps.html","Academies & camps"),("xgens.html","XGENS"),("communities.html","Communities"),("playing-field.html","Playing Field of Life"),("schools.html","For schools"),("about.html","About")]
ADDR='DIGIVATIONS XGENS COMMUNITIES · 757 Warren Road, Suite 4988, Ithaca, NY 14850 · <a href="mailto:Dr.Steve@DIGIVATIONSXGENS.org">Dr.Steve@DIGIVATIONSXGENS.org</a>'
SERVICE_CONTEXT = {
    "college-guidance.html": ("college-university", "K–12, college &amp; university"),
    "graduate-planner.html": ("graduate-professional", "Graduate, law &amp; professional schools"),
    "career-development.html": ("career-talent", "Career, talent &amp; innovation"),
    "creative-production.html": ("creative-pathways", "Music, arts &amp; creative professions"),
    "innovation-consulting.html": ("institutions-industry", "Institutions, industry &amp; economic development"),
}
def page(fn,title,desc,body,extra_head="",script=""):
    if fn in PROTECTED_PAGES or fn not in BUILD_ONLY:
        return
    # The four expanded planning pages and their scripts must stay in sync
    # even when a returning visitor has the previous scripts in browser cache.
    cache_versioned = {
        "career-development.html": "professional-pathways.js",
        "innovation-consulting.html": "professional-pathways.js",
        "college-guidance.html": "education-pathways.js",
        "graduate-planner.html": "applicant-profile.js",
    }
    if fn in cache_versioned:
        name = cache_versioned[fn]
        digest = hashlib.sha256(Path(__file__).resolve().with_name(name).read_bytes()).hexdigest()[:16]
        script = script.replace(f'src="{name}"', f'src="{name}?v={digest}"')
    if fn in SERVICE_CONTEXT:
        anchor, label = SERVICE_CONTEXT[fn]
        contextual = f'<div class="wrap"><p class="small" aria-label="Service pathway"><a href="communities.html#services">Architecture of Discovery™ 360° services</a> · <a href="communities.html#{anchor}">{label}</a></p></div>'
        body = body.replace("</header>", "</header>" + contextual, 1)
    canonical = f'<link rel="canonical" href="{BASE_URL}/{"" if fn == "index.html" else fn}">' if fn in CANONICAL_PAGES else ""
    footer_links = SITE_LINKS if fn in CANONICAL_PAGES else ""
    staff_link = ' · <a href="staff.html">Staff</a>' if fn in {"index.html", "communities.html"} else ""
    priority_pages = {"index.html", "media-center.html", "giving-center.html"}
    priority_nav = [("media-center.html", "Media &amp; Publications"), ("media-center.html#membership", "Membership"), ("giving-center.html", "Support Our Mission")]
    nav_items = NAV[:1] + priority_nav + NAV[1:] if fn in priority_pages else NAV
    nav="".join(f'<a class="n" href="{h}"{" aria-current=\"page\"" if h==fn else ""}>{l}</a>' for h,l in nav_items)
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{canonical}
<link rel="stylesheet" href="site.css{"?v=media-membership-20261221" if fn in priority_pages else ""}">
{extra_head}
</head>
<body>
<nav class="topnav{" home-nav" if fn=="index.html" else ""}" aria-label="Site"><div class="wrap"><a class="brand" href="index.html">DIGI<span>VATIONS</span></a>{nav}</div></nav>
{body}
<footer><div class="wrap">
{footer_links}
<p>{ADDR}</p>
<p>DIGIVATIONS is a NASA award-winning 501(c)(3) education nonprofit. We correspond about youth programmes only with parents, guardians, educators and organisations, never directly with students.</p>
<p>Copyright © 2026 DIGIVATIONS XGENS COMMUNITIES. DIGIVATIONS is a trademark of Steven Lee Berman. All rights reserved.{staff_link}</p>
</div></footer>
{script}
</body>
</html>'''
    Path(fn).write_text(_metrics_module.transform_page(fn, html, _metrics_tag), encoding="utf-8")

PILLARS='<div class="pillars"><span class="pill">STEM</span><span class="pill">ARTS</span><span class="pill">HUMANITIES</span><span class="pill">KINESTHETICS</span></div>'
SUMMER_BLOCK='''<section><div class="wrap">
<h2>Summer 2027 academies and camps</h2>
<p>July 4 – August 14, 2027 · Ages 9–14 and 13–18 · Multiple summer sessions</p>
<p>Located steps from Cornell’s Cascadilla Gorge. Explore Cornell and experience the natural wonders of Ithaca and the Finger Lakes.</p>
<a class="poster" href="summer-2027-approved-full.png" aria-label="View the complete Summer 2027 poster at full resolution"><picture><source type="image/webp" srcset="summer-2027-approved-960.webp 960w, summer-2027-approved-1920.webp 1920w" sizes="(max-width: 1004px) calc(100vw - 44px), 960px"><img src="summer-2027-approved-full.png" width="3600" height="2753" alt="DIGIVATIONS Summer 2027 camps and academies: programme photographs, the Architecture of Discovery and the STEM, arts, humanities and kinesthetics curriculum, website, contact addresses and QR code."></picture></a>
<p class="small">Tap or click the poster to view it at full resolution.</p>
<a class="btn" href="https://digivationsacademiesandcamps.org">Register for Summer 2027</a>
</div></section>'''

SERVICE_DIRECTORY = '<div class="grid">\n<article class="card dg" id="k12-pathways"><h3>K–12 education &amp; school pathways</h3><p>For parents, guardians, counselors and schools: middle and high school trajectory planning, homeschool, Model UN, public/private school choices, trades and vocational exploration.</p><a class="more" href="college-guidance.html#education-pathways">Explore K–12 and alternative education pathways →</a><a class="more" href="schools.html">School programmes and educator inquiries →</a></article>\n<article class="card dg" id="college-university"><h3>College &amp; university</h3><p>Academic direction, admissions planning, interdisciplinary interests, extracurricular experiences, internships and preparation for the next academic or professional step.</p><a class="more" href="college-guidance.html">Explore college and applicant guidance →</a><a class="more" href="college-guidance.html#education-pathways">Education pathway worksheet →</a></article>\n<article class="card dg" id="graduate-professional"><h3>Graduate, law &amp; professional schools</h3><p>Personalized planning inquiries, school comparisons, application workbooks, tasks and verified deadlines.</p><a class="more" href="graduate-planner.html">Open the application planner →</a><a class="more" href="graduate-planner.html#planning-products">Explore personalized planning products →</a></article>\n<article class="card dg" id="career-talent"><h3>Career, talent &amp; innovation pathways</h3><p>Early-career through senior professionals, athletics, vocations, technology, invention, entrepreneurship, leadership, mentoring and project management.</p><a class="more" href="career-development.html">Explore career development →</a><a class="more" href="career-development.html#professional-pathways">Explore professional and innovation pathways →</a></article>\n<article class="card dg" id="creative-pathways"><h3>Music, arts &amp; creative professions</h3><p>Composition, performance, creative portfolios, music, theatre, film, television, casting, talent development, arts education and academic collaboration.</p><a class="more" href="creative-production.html">Explore academic and creative services →</a><a class="more" href="creative-production.html#professional-pathways">Explore music and creative pathways →</a></article>\n<article class="card dg" id="institutions-industry"><h3>Institutions, industry &amp; economic development</h3><p>School and university recruitment, institutional innovation, manufacturing, emerging technology, teams, enterprise and talent needs. Inquire about research and advisory services.</p><a class="more" href="innovation-consulting.html">Explore institutional innovation consulting →</a><a class="more" href="innovation-consulting.html#talent-needs">Organizational talent and recruitment →</a></article>\n<article class="card pfc" id="lifelong-development"><h3>Human flourishing &amp; lifelong development</h3><p>The Playing Field of Life™: a 90-day programme for adults at a turning point, with a youth track for ages 12 to 18 offered through schools and families.</p><a class="more" href="playing-field.html">Explore The Playing Field of Life →</a></article>\n</div>'

# HOME
page("index.html","DIGIVATIONS · NASA award-winning education since 1998",
"DIGIVATIONS joins science, the arts, the humanities and movement. Institute, academies and camps, XGENS Communities and The Playing Field of Life.",
f'''<header class="hero audience-hero"><div class="wrap">
<div class="audience-intro">
<div class="audience-intro-copy">
<p class="eyebrow">NASA award-winning education nonprofit · Since 1998</p>
<h1>Discover. Create. Thrive.</h1>
<p class="lead">From childhood to lifelong professional growth, DIGIVATIONS brings science, the arts, the humanities and movement together.</p>
<p class="audience-location">Ithaca, New York · The Finger Lakes</p>
</div>
<div class="audience-scenery">
<img class="audience-gorge" src="finger-lakes-gorge.webp" width="512" height="740" alt="A tall waterfall surrounded by autumn forest and a deep rocky gorge" fetchpriority="high">
<img class="audience-cascade" src="finger-lakes-cascade.webp" width="512" height="600" alt="Cascading water over layered rock in the Finger Lakes region">
</div>
</div>
<nav class="engagement-nav" aria-label="Publications, membership and giving">
<a class="engagement-link" href="media-center.html"><strong>Media &amp; Publications</strong><span>Books, journals &amp; ideas</span></a>
<a class="engagement-link" href="{SUBSTACK_SITE}" data-metrics-event="newsletter_link_click" rel="noreferrer"><strong>Read our Substack</strong><span>Original articles &amp; insights</span></a>
<a class="engagement-link" href="media-center.html#membership"><strong>Become a Member</strong><span>Community, professional &amp; institutional</span></a>
<a class="engagement-link engagement-giving" href="giving-center.html"><strong>Support Our Mission</strong><span>Give to our educational nonprofit</span></a>
</nav>
<nav class="audience-directory" aria-label="Explore DIGIVATIONS by audience">
<h2>Find your pathway</h2>
<div class="audience-group">
<h3>Young learners, families &amp; schools</h3>
<div class="audience-grid">
<a class="audience-card kids" href="#kids"><strong>Youth</strong><span>Ages 9–14 · Camps &amp; discovery</span><span class="audience-arrow" aria-hidden="true">→</span></a>
<a class="audience-card teens" href="#teens"><strong>Teens</strong><span>Ages 13–18 · Academies &amp; Model UN</span><span class="audience-arrow" aria-hidden="true">→</span></a>
<a class="audience-card parents" href="#families-schools"><strong>Parents &amp; guardians</strong><span>Programmes, guidance &amp; registration</span><span class="audience-arrow" aria-hidden="true">→</span></a>
<a class="audience-card schools" href="schools.html"><strong>Educators &amp; schools</strong><span>Curriculum, school programmes &amp; training</span><span class="audience-arrow" aria-hidden="true">→</span></a>
</div>
</div>
<div class="audience-group">
<h3>Higher education, careers &amp; enterprise</h3>
<div class="audience-grid">
<a class="audience-card college" href="#college-university"><strong>College &amp; university</strong><span>Admissions &amp; academic pathways</span><span class="audience-arrow" aria-hidden="true">→</span></a>
<a class="audience-card graduate" href="#graduate-professional"><strong>Graduate &amp; professional school</strong><span>Law, medicine, engineering &amp; more</span><span class="audience-arrow" aria-hidden="true">→</span></a>
<a class="audience-card career" href="#career-talent"><strong>Professionals &amp; creatives</strong><span>Careers, innovation, talent &amp; the arts</span><span class="audience-arrow" aria-hidden="true">→</span></a>
<a class="audience-card enterprise" href="#institutions-industry"><strong>Institutions &amp; industry</strong><span>Research, consulting &amp; talent needs</span><span class="audience-arrow" aria-hidden="true">→</span></a>
</div>
</div>
<div class="audience-extra">
<a href="#lifelong-development">Human flourishing</a>
<a href="#architecture-services">All 360° services</a>
</div>
</nav>
</div></header>
{SUMMER_BLOCK}
<section><div class="wrap">
<h2>WHY DIGIVATIONS? — The Architecture of Discovery</h2>
<p>Explore an interconnected educational ecosystem where curiosity, imagination, creativity, collaboration and discovery cultivate human flourishing.</p>
<a class="btn" href="discovery/">Explore the Discovery Experience</a>
</div></section>
<section><div class="wrap">
<h2>Nearly three decades of results</h2>
<div class="stats">
<div class="stat"><div class="n">1998</div><div class="l">DIGIVATIONS founded</div></div>
<div class="stat"><div class="n">3</div><div class="l">peer-reviewed NASA grants for our institutes and camps</div></div>
<div class="stat"><div class="n">~5,000</div><div class="l">students taught</div></div>
<div class="stat"><div class="n">~2,000</div><div class="l">educators trained</div></div>
</div>
<p style="margin-top:22px">Our DIGIVATIONS XGENS Model UN delegations have taken part in conferences at Cornell, Harvard and Yale, and at the United Nations in New York and Geneva.</p>
</div></section>
<section id="families-schools"><div class="wrap">
<h2>For families, schools &amp; young learners</h2>
<div class="youth-pathways">
<article class="card dg" id="kids"><h3>Youth · Ages 9–14</h3><p>Explore, imagine and make: summer camps, creative science, storytelling and hands-on discoveries.</p><a class="more" href="academies-and-camps.html">Explore camps and academies →</a></article>
<article class="card dg" id="teens"><h3>Teens · Ages 13–18</h3><p>Build projects, explore future interests, experience pre-collegiate learning and develop global leadership.</p><a class="more" href="academies-and-camps.html">Explore teen academies →</a><a class="more" href="xgens.html">Explore Model UN and XGENS →</a><a class="more" href="college-guidance.html#education-pathways">Explore education pathways →</a></article>
</div>
<p class="small">Youth enquiries and registration are handled through parents, guardians, educators or organisations.</p>
<h3>Our programmes</h3>
<div class="grid">
<div class="card dg"><b>DIGIVATIONS Institute</b>The home of our NASA award-winning curriculum and of professional development for educators.<a class="more" href="institute.html">The Institute →</a></div>
<div class="card dg"><b>DIGIVATIONS academies and camps</b>Hands-on programmes for middle and high school students, now based in Ithaca, New York.<a class="more" href="academies-and-camps.html">Academies and camps →</a></div>
<div class="card dg"><b>DIGIVATIONS XGENS</b>A global Model UN programme and delegation, a 17 UN Sustainable Development Goals Institute, homeschool programming and courses.<a class="more" href="xgens.html">XGENS →</a></div>
<div class="card pfc"><b>The Playing Field of Life™ for young people</b>A youth track for ages 12 to 18 offered through schools and families.<a class="more" href="playing-field.html">Explore The Playing Field of Life →</a></div>
</div>
</div></section>
<section><div class="wrap">
<h2>For schools, districts and families</h2>
<p>We work with principals, teachers, counsellors, districts, BOCES, independent schools, parent associations and youth organisations to bring DIGIVATIONS programmes to students in grades 6 to 12.</p>
<a class="btn" href="schools.html">Bring DIGIVATIONS to your school</a>
</div></section>
<section id="architecture-services"><div class="wrap">
<h2>The Architecture of Discovery™ — 360° Pathways &amp; Advisory Services</h2>
<p>DIGIVATIONS COMMUNITIES connects learning, talent, creativity, innovation and economic development across a lifetime. Choose the audience or pathway that fits your goals.</p>
{SERVICE_DIRECTORY}
<p><a class="btn" href="communities.html#services">Explore the full service directory</a> <a href="communities.html">DIGIVATIONS COMMUNITIES</a></p>
</div></section>
<section id="media-resources"><div class="wrap">
<h2>Media, Knowledge &amp; Nonprofit Support</h2>
<div class="grid">
<article class="card dg"><h3>Media &amp; Knowledge</h3><p>Explore Substack, books, and planned organizational media, podcasts and interviews.</p><a class="more" href="media-center.html">Media &amp; Knowledge Center →</a><p class="small"><a href="{STEVEN_SITE}">StevenLeeBerman.org</a> · <a href="{SOUNDQUEST_SITE}">Anne’s SoundQuest Studio</a></p></article>
<article class="card dg"><h3>Membership</h3><p>Explore planned General, Professional and Institutional &amp; Leadership community memberships.</p><a class="more" href="media-center.html#membership">Explore membership →</a></article>
<article class="card pfc"><h3>Giving Center</h3><p>Support our NASA award-winning nonprofit educational mission. Charitable gifts are separate from subscriptions, memberships and tuition.</p><p>{donation_ctas()}</p><a class="more" href="giving-center.html">Explore the Giving Center →</a></article>
</div>
</div></section>''')

# INSTITUTE
page("institute.html","DIGIVATIONS Institute","The DIGIVATIONS Institute: NASA award-winning STEM + ARTS + HUMANITIES + KINESTHETICS curriculum and educator development.",
f'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS Institute · founded 2015</p>
<h1>A curriculum the whole student can use.</h1>
<p class="lead">The Institute develops and teaches the DIGIVATIONS curriculum, recognised through three peer-reviewed NASA grants for our institutes and camps.</p></div></header>
<section><div class="wrap">
<h2>STEM + ARTS + HUMANITIES + KINESTHETICS</h2>
{PILLARS}
<p>Students learn science and engineering alongside the arts, the humanities and physical, hands-on activity, because real discovery draws on all of them at once.</p>
<h3>For educators</h3>
<p>The Institute has trained around 2,000 educators. We offer professional development for teachers, department heads and district teams who want to bring this approach into their own classrooms.</p>
<h3>Founders</h3>
<p>Founded as a nonprofit in 2015 by Dr. Steven Lee Berman, a materials engineer, inventor and intellectual property attorney, and Anne Deane Berman, PhD, a composer and educator.</p>
<a class="btn" href="schools.html">Ask about educator programmes</a>
</div></section>''')

# ACADEMIES
page("academies-and-camps.html","DIGIVATIONS academies and camps","Hands-on DIGIVATIONS academies and camps for middle and high school students, based in Ithaca, New York.",
f'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS academies and camps · Ithaca, New York</p>
<h1>Real labs, real questions, real work.</h1>
<p class="lead">Our academies and camps give middle and high school students hands-on experience across science, the arts, the humanities and movement.</p></div></header>
{SUMMER_BLOCK}
<section><div class="wrap">
<h2>What students do</h2>
{PILLARS}
<p>Since 2023 our programmes have been based in Ithaca. Recent students visited research laboratories at Cornell University, the Cornell synchrotron and the Johnson Museum of Art, then built and presented work of their own.</p>
<div class="grid">
<div class="card dg"><b>Summer camps</b>Immersive sessions combining lab visits, making, performance and reflection.</div>
<div class="card dg"><b>Academies</b>Longer programmes that follow a project from first question to finished work.</div>
<div class="card dg"><b>Model UN</b>Through <a href="xgens.html">DIGIVATIONS XGENS</a>, students train and join delegations to Cornell, Harvard, Yale and the UN in New York and Geneva.</div>
</div>
<p style="margin-top:22px"><b>Sliding-scale tuition scholarships:</b> reductions of up to $1,000 help children and young people take part in DIGIVATIONS Camp Demigod Institute’s overnight innovation and literary academies, pre-collegiate academies, Model UN and the 17 UN Sustainable Development Goals Institute.</p>
<p class="note">For programme details and fees, visit our <a href="https://digivationsacademiesandcamps.org">academies and camps website</a>. Parents, guardians and schools can also contact us using the form on the <a href="schools.html">For schools</a> page.</p>
</div></section>''')

# COMMUNITIES
page("xgens.html","DIGIVATIONS XGENS · Model UN, 17 UN SDGs Institute and homeschool","DIGIVATIONS XGENS: a global Model UN programme and delegation, a 17 UN Sustainable Development Goals Institute, homeschool programming and courses across STEM, arts, humanities and kinesthetics.",
f'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS XGENS · 17 UN SDG impact</p>
<h1>Creating, learning, making, MUNing, swordsmanship, engaging and questing.</h1>
<p class="lead">The where, what and why of DIGIVATIONS XGENS: a global Model UN programme and delegation, a 17 UN Sustainable Development Goals Institute, homeschool programming and courses that develop the whole young person.</p>
<a class="btn" href="schools.html#enquire">Register interest for 2027</a></div></header>
<section><div class="wrap">
<h2>The where</h2>
<p>DIGIVATIONS XGENS has run at DIGIVATIONS House in Ithaca, near Cornell University (July and August 2025), at UCLA (August 2025) and online.</p>
<h2 style="margin-top:30px">The what</h2>
<div class="grid">
<div class="card dg"><b>A global Model UN programme</b>Its own Model UN training environment and years of experience, with a proven 360-degree focus on the whole young person.</div>
<div class="card dg"><b>A summer Model UN Institute</b>Builds advocacy, research, writing and international diplomacy skills, with experiential training to qualify as a DIGIVATIONS XGENS delegate.</div>
<div class="card dg"><b>A delegation</b>Takes part in Model UN conferences nationally and internationally, including Cornell, Harvard, the United Nations in New York and Geneva, and Yale.</div>
<div class="card dg"><b>17 UN Sustainable Development Goals Institute</b>Students study the SDGs’ 169 targets, choose at least one to own, and implement it locally, regionally, nationally or internationally.</div>
<div class="card dg"><b>Homeschool</b>XGENS serves as a homeschool and offers homeschool programming, with credit for completed coursework.</div>
<div class="card dg"><b>Overnight innovation and literary academies</b>Immersive academies alongside the SDG Institute.</div>
</div>
<h3>Courses</h3>
{PILLARS}
<p><b>STEM:</b> AI, AR and VR to bioengineering, commercial space, design thinking, genetics, intelligent infrastructure, regenerative design, sustainability and multidisciplinary fields.<br>
<b>Arts:</b> design, film, music and visual arts.<br>
<b>Humanities:</b> ancient civilisations, languages, literature, mythology, writing and theatre.<br>
<b>Kinesthetics:</b> theatrical swordplay and various sports.</p>
</div></section>
<section><div class="wrap">
<h2>The why</h2>
<ul>
<li>A vital background for success in college, university and careers.</li>
<li>Stronger CVs for college, university and career.</li>
<li>Better oral and written advocacy, writing, research and international diplomacy skills.</li>
<li>Model UN is a well-recognised and valued extracurricular.</li>
<li>Students can be DIGIVATIONS XGENS delegates whether or not their high school offers Model UN.</li>
<li>Community service credit, plus shadowing and internship opportunities.</li>
<li>Credit for coursework completed in the XGENS homeschool.</li>
<li>Lifetime friendships with like-minded people.</li>
</ul>
<h3>Recent delegations</h3>
<p>Yale Model UN (YMUN LI), New Haven, January 23–26, 2026, and Harvard Model UN 2026, Boston, January 29–February 1, 2026.</p>
<h3>DIGIVATIONS Intellectual Property Accelerator and Incubator Network</h3>
<p>Opportunities to advance education, environmentalism, equity, food and water security, sustainable infrastructure and the future of work with purpose, and to reduce poverty and social injustice.</p>
<p class="note">2027 dates for the summer institutes and delegations will be announced here. Parents, guardians and schools can <a href="schools.html#enquire">register interest</a>.</p>
</div></section>
<section><div class="wrap">
<h2>Part of DIGIVATIONS XGENS Communities</h2>
<p>XGENS was established in 2017 by Steven Lee Berman and Anne Deane Berman. Since 2023 it has been part of DIGIVATIONS XGENS Communities, which also offers <a href="playing-field.html">The Playing Field of Life™</a> for adults.</p>
</div></section>''')

# SCHOOLS
page("schools.html","DIGIVATIONS for schools, districts and families","Bring DIGIVATIONS programmes to middle and high school students: in-school programmes, educator development, academies and camps.",
f'''<header class="hero"><div class="wrap"><p class="eyebrow">For schools, districts and families</p>
<h1>Bring DIGIVATIONS to your students.</h1>
<p class="lead">For principals, teachers, counsellors, district and BOCES leaders, independent schools, parent associations and youth organisations serving grades 6 to 12.</p></div></header>
<section><div class="wrap">
<h2>Ways to work with us</h2>
<div class="grid">
<div class="card dg"><b>In-school programmes</b>Workshops and project units built on STEM + ARTS + HUMANITIES + KINESTHETICS.</div>
<div class="card dg"><b>Educator development</b>Professional development for teachers and department teams through the DIGIVATIONS Institute.</div>
<div class="card dg"><b>Academies and camps</b>Places for your students in our Ithaca academies and summer camps.</div>
<div class="card pfc"><b>The Playing Field of Life, youth track</b>A version of the programme for ages 12 to 18, offered only through schools, parents and guardians.</div>
</div>
</div></section>
<section id="enquire"><div class="wrap">
<h2>Start a conversation</h2>
<p class="small">This form is for adults: educators, administrators, parents, guardians and organisation leaders. Please do not submit students’ personal information.</p>
<form id="sch">
<div class="f"><label for="n">Your name</label><input id="n" type="text" name="name" required></div>
<div class="f"><label for="r">Your role</label><select id="r" name="role"><option>Principal or head of school</option><option>Teacher or department head</option><option>Counsellor</option><option>District or BOCES leader</option><option>Parent or guardian</option><option>Youth organisation leader</option><option>Other</option></select></div>
<div class="f"><label for="o">School or organisation</label><input id="o" type="text" name="organisation" required></div>
<div class="f"><label for="e">Email</label><input id="e" type="email" name="email" required></div>
<div class="f"><label for="l">City and state or province</label><input id="l" type="text" name="location"></div>
<div class="f checks"><label style="font-weight:bold;color:var(--indigo)">Interested in</label>
<label><input type="checkbox" name="interest" value="In-school programmes"> In-school programmes</label>
<label><input type="checkbox" name="interest" value="Educator development"> Educator development</label>
<label><input type="checkbox" name="interest" value="Academies and camps"> Academies and camps</label>
<label><input type="checkbox" name="interest" value="Playing Field of Life youth track"> The Playing Field of Life youth track</label></div>
<div class="f"><label for="m">Anything else we should know?</label><textarea id="m" name="message"></textarea></div>
<div class="f"><label><input type="checkbox" name="adult" required> I am 18 or older. Parents and guardians write on behalf of young people.</label></div>
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<p><button class="btn" type="submit">Prepare email</button></p><p class="small" id="sent" data-digi-status role="status" aria-live="polite"></p>
</form>
</div></section>''',script='<script src="forms.js" defer></script>')

# ABOUT
page("about.html","About DIGIVATIONS","The history and leadership of DIGIVATIONS, DIGIVATIONS Institute, XGENS and DIGIVATIONS XGENS Communities.",
'''<header class="hero"><div class="wrap"><p class="eyebrow">About</p><h1>Since 1998.</h1>
<p class="lead">DIGIVATIONS began as a meeting place for technology, entertainment and education, and grew into a family of education nonprofits.</p></div></header>
<section><div class="wrap">
<h2>Our history</h2>
<ul class="timeline">
<li><b>1998</b> · DIGIVATIONS founded by Dr. Steven Lee Berman at UCLA.</li>
<li><b>2000</b> · The DIGIVATIONS Conference at the Bacara, Santa Barbara, brings together more than 1,000 leaders from entertainment, technology and industry with world-class faculty.</li>
<li><b>2010 onward</b> · DIGIVATIONS established as a Canadian corporation, then as a Washington nonprofit and federal 501(c)(3), with camps and institutes to follow.</li>
<li><b>2015</b> · Steven and Anne Berman found the DIGIVATIONS Institute.</li>
<li><b>2017</b> · XGENS established.</li>
<li><b>2023</b> · DIGIVATIONS XGENS Communities founded; academies and camps begin in Ithaca, New York.</li>
</ul>
<h2>Leadership</h2>
<p><b>Dr. Steven Lee Berman</b>, Founder and CEO, is a materials engineer (Rutgers), inventor and intellectual property attorney (Cardozo), admitted to the bar of the U.S. Supreme Court, who has spent four decades building programmes that turn ideas into realised work.</p>
<p><b>Anne Deane Berman, PhD</b>, Co-founder, is a composer and educator.</p>
<h3>Board of Advisors</h3>
<p><b>Professor Paul Weiss</b>, Board of Advisors.</p>
<p class="note" data-placeholder="roald-hoffmann"><b>Roald Hoffmann</b> · [PLACEHOLDER: title and short biography to be added]</p>
<h3>Advisory and board leadership has also included</h3>
<p>Chuck Dages (formerly Warner Bros.), Steven Morley (formerly QUALCOMM) and Hassan Miah (formerly CAA and Intel).</p>
<h3>Contact</h3>
<p>757 Warren Road, Suite 4988, Ithaca, NY 14850<br><a href="mailto:Dr.Steve@DIGIVATIONSXGENS.org">Dr.Steve@DIGIVATIONSXGENS.org</a> · 650-441-5100</p>
</div></section>''')

# COMMUNITIES
page("communities.html","DIGIVATIONS COMMUNITIES · Innovation pipeline, advising and workforce development","DIGIVATIONS COMMUNITIES connects people and organisations to enable new innovative thinking, products, businesses and educational paradigms. College and career advising, workforce development and innovation pipeline consulting.",
f'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS COMMUNITIES · <a href="https://digivationscommunities.org" target="_blank" rel="noopener" style="color:inherit">DIGIVATIONSCOMMUNITIES.org</a> · DIGIVATIONS founded 1998</p>
<h1>Connecting people who might not otherwise meet, to create what none could alone.</h1>
<p class="lead">DIGIVATIONS COMMUNITIES is focused on innovation pipeline development as well as education and learning. Individuals and organisations connect with others they might not otherwise readily meet, to collaborate and open new opportunities, with access to business development, mentoring and other resources.</p>
<p>DIGIVATIONS COMMUNITIES is an accelerator, incubator and collaboratory for multidisciplinary talents to connect through discovery, innovation and new enterprises.</p>
<a class="btn" href="#services">Explore services</a><a class="btn ghost" href="#join">Membership inquiries</a><a class="btn ghost" href="#join">Giving inquiries</a></div></header>
<section><div class="wrap">
<h2>STEM + ARTS + HUMANITIES + KINESTHETICS</h2>
{PILLARS}
<p>DIGIVATIONS was founded in 1998. Communities brings together scientific, technical, artistic, humanistic and embodied ways of thinking to support discovery and create new possibilities.</p>
<h2 id="services">The Architecture of Discovery™ — 360° Pathways &amp; Advisory Services</h2>
<p>Choose a pathway for individuals, families, counselors, schools, universities, industry or institutions. Each service page explains what you can use today and what may be requested as an advisory engagement.</p>
{SERVICE_DIRECTORY}
<p><a href="media-center.html">Media &amp; Knowledge Center</a> · <a href="giving-center.html">Giving Center</a></p>
<h3>Who we serve</h3>
<p>Students (and their parents) in high school, college and university, graduate and professional schools; faculty; and early-career and established professionals.</p>
<p>We also serve institutions and organisations, including applicants to graduate and professional schools. Adults inquire for themselves. Parents or guardians make contact on behalf of young people under 18.</p>
<h3>Built on years of expertise</h3>
<p>Business, design thinking, economics, education, entrepreneurship, corporate and intellectual property law, organisational development, management, and advanced scientific research and technology development.</p>
<h3>Our driving mission</h3>
<p>To fluidly connect others to enable new innovative thinking, methods, products, processes and businesses, as well as new educational paradigms.</p>
</div></section>
<section id="join"><div class="wrap">
<h2>Founding membership inquiries</h2>
<p>DIGIVATIONS COMMUNITIES is developing organically under the auspices of the DIGIVATIONS INSTITUTE 501(c)(3) educational nonprofit, supported by charitable giving. Earlier materials described a founding-member donation alongside a discounted yearly subscription. That proposal is not an active offer: this site does not sell a membership subscription or promise a discount. Any separately authorized commercial service would have its own terms and price; donations do not pay tuition or commercial fees.</p>
<p>We invite you to explore our offerings and get in touch. Donations support the nonprofit educational mission and are separate from tuition and commercial service fees. No donation, tuition or service payment is accepted through this website, and an inquiry does not initiate a payment.</p>
<p class="note">No donation link is configured. To discuss charitable support, an adult may <a href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=DIGIVATIONS%20COMMUNITIES%20donation%20inquiry">email the DIGIVATIONS team</a>. Any email must be reviewed and sent by you.</p>
<form id="cm" data-digi-form="Communities">
<div class="f"><label for="cn">Name</label><input id="cn" type="text" name="name" required></div>
<div class="f"><label for="ce">Email</label><input id="ce" type="email" name="email" required></div>
<div class="f"><label for="cr">I am</label><select id="cr" name="role"><option>A parent of a high school student</option><option>A college, graduate or professional student</option><option>Faculty</option><option>An early-career professional</option><option>An established professional</option><option>An organisation or company</option></select></div>
<div class="f checks"><label style="font-weight:bold;color:var(--indigo)">Interested in</label>
<label><input type="checkbox" name="interest" value="College and career advising"> College and career advising</label>
<label><input type="checkbox" name="interest" value="Workforce development"> Workforce development and the future of work</label>
<label><input type="checkbox" name="interest" value="Innovation pipeline consulting"> Innovation pipeline consulting</label>
<label><input type="checkbox" name="interest" value="Founding membership"> Founding membership (interest only; no payment)</label></div>
<div class="f"><label for="cmsg">Tell us about your interests</label><textarea id="cmsg" name="message"></textarea></div>
<div class="f"><label><input type="checkbox" name="adult" required> I am 18 or older. Parents and guardians write on behalf of young people.</label></div>
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<p><button class="btn" type="submit">Send my information</button></p><p class="small" id="csent" data-digi-status role="status" aria-live="polite"></p>
</form>
<p class="small">Please do not submit information about anyone under 18; parents and guardians may write on their child’s behalf.</p>
<p style="margin-top:26px">Thank you for the opportunity to learn more about your interests.</p>
<p>All the best,<br><b>Drs. Steve and Anne Berman</b><br>Founders, DIGIVATIONS</p>
<p class="note">DIGIVATIONS’ mission since its inception, teaching more than 5,000 students and 2,000 educators: “Inspiring the Next Generation of Innovators, Mentors and Leaders.”</p>
</div></section>''',script='<script src="forms.js" defer></script>')

# COMMUNITY SERVICES
page("college-guidance.html","College and graduate school planning · DIGIVATIONS COMMUNITIES","Planning conversations for college students and graduate or professional school applicants, with an editable browser-only application planner.",
f'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS COMMUNITIES · DIGIVATIONS founded 1998</p>
<h1>Make a thoughtful next move in education.</h1>
<a class="btn" href="#education-pathways">Explore education pathways</a>
<p class="lead">College students and graduate or professional school applicants can bring questions, interests and next steps into a multidisciplinary planning conversation.</p>
<a class="btn" href="graduate-planner.html">Open the application planner</a>
<a class="btn ghost" href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=College%20and%20applicant%20planning%20inquiry">Request an adult conversation</a></div></header>
<section><div class="wrap">
<h2>Planning that starts with your goals</h2>
<div class="grid">
<div class="card dg"><b>College students</b>Clarify academic and creative interests, explore interdisciplinary pathways and organize questions for advisors.</div>
<div class="card dg"><b>Graduate and professional applicants</b>Compare programs, track application materials and plan tasks against deadlines you verify with each institution.</div>
<div class="card dg"><b>Parents and mentors</b>Support young people while keeping application choices and personal information in their control.</div>
</div>
<h2 style="margin-top:30px">A whole-person perspective</h2>
{PILLARS}
<p>STEM + ARTS + HUMANITIES + KINESTHETICS are equally valued. A useful plan can include research, practice, creativity, communication, wellbeing and the realities of time and resources.</p>
<p class="note">The planner contains no school recommendations, admissions statistics, automatic deadline updates or admissions guarantees. Verify requirements and dates with each school. Do not enter sensitive personal information.</p>
<p class="small">The inquiry link opens your email program; nothing is delivered unless you review and send it. Adults may contact us directly. For anyone under 18, a parent or guardian must make contact.</p>
</div></section>
<section id="education-pathways"><div class="wrap">
<h2>Education pathways and personalized planning</h2>
<p>Explore an individual educational trajectory from middle school through college, vocational training and professional study. Families, adult learners, counselors and institutions may request independent workbooks or personalized advisory services.</p>
<div class="grid">
<div class="card dg"><b>College advising</b>College and major exploration, application strategy, academic preparation, financial-aid research and decision planning.</div>
<div class="card dg"><b>Homeschool services</b>Individualized curriculum planning, interdisciplinary projects, learning portfolios, progress review and transitions to school or higher education.</div>
<div class="card dg"><b>Model UN and XGENS preparation</b>Country and issue research, position papers, speeches, debate, diplomacy, negotiation and resolution writing.</div>
<div class="card dg"><b>Middle school trajectory</b>Explore interests, academic and creative foundations, enrichment and school environments ahead of high school.</div>
<div class="card dg"><b>High school trajectory</b>Compare public, private, independent and homeschool education, course pathways, extracurricular activities, college preparation and career options.</div>
<div class="card dg"><b>Trades and career-technical education</b>Explore vocational programs, skilled trades, apprenticeships, technical certificates and community-college paths without treating a four-year degree as the only option.</div>
</div>
<h3 id="student-profile">Start with the whole student</h3>
<p>Tell us about the learner’s interests, strengths, experiences and aspirations. Complete this profile once to use it with any of the six planning pathways. Every field is optional; use general descriptions, not identifying information.</p>
<p class="note">For adults, parents, guardians and counselors working with students. Keep names, contact details, financial records, transcripts, and private information out of this worksheet. Your profile stays in this browser tab and disappears on reload or closing; export it first. No information is sent to DIGIVATIONS.</p>
<fieldset class="planner-fieldset"><legend>Student interests, strengths and experiences</legend>
<div class="planner-form-grid" id="education-profile-fields"></div>
<div class="planner-tools"><button type="button" class="btn" id="education-profile-export">Export student profile</button><button type="button" class="btn ghost planner-ghost" id="education-profile-clear">Clear student profile</button></div>
<p class="small" id="education-profile-status" role="status" aria-live="polite"></p>
</fieldset>
<h3>Start a pathway worksheet</h3>
<p>Explore preparation for medicine, veterinary medicine, nursing, allied healthcare, materials science, engineering, law, finance, constitutional governance, human rights, sustainability, nonprofit leadership and real estate. Verify program requirements and credential pathways with the relevant institutions.</p>
<p class="note">For adults, parents, guardians and counselors working with students. Use general planning notes only: do not enter names, contact information, transcripts, financial records or other sensitive information. Your worksheet stays in this tab; export it before closing or reloading. Nothing is uploaded. Actual program, admissions and regulatory requirements must be verified with the relevant institutions or authorities.</p>
<fieldset class="planner-fieldset"><legend>Choose a planning pathway</legend>
<div class="f"><label for="pathway-choice">Pathway</label><select id="pathway-choice"><option value="college">College advising</option><option value="homeschool">Homeschool services</option><option value="modelun">Model UN and XGENS preparation</option><option value="middle">Middle school trajectory</option><option value="high">High school trajectory</option><option value="trades">Trades and career-technical pathways</option><option value="premed">Pre-medicine and human health professions</option><option value="preveterinary">Pre-veterinary medicine and animal science</option><option value="nursing-education">Nursing, advanced practice and allied health education</option><option value="engineering-education">Engineering and materials science education</option><option value="prelaw">Pre-law, legal education and law school planning</option><option value="finance-education">Finance, business and corporate development education</option><option value="civic-law-education">Constitutional law, human rights and civic education</option><option value="environment-community-education">Environment, nonprofit leadership and real estate education</option></select></div>
<div id="pathway-rows"></div>
<div class="planner-tools"><button class="btn" type="button" id="pathway-export">Export profile and Excel-compatible worksheet</button><button class="btn ghost planner-ghost" type="button" id="pathway-clear">Clear current worksheet</button></div>
<p class="small" id="pathway-status" role="status" aria-live="polite"></p>
</fieldset>
<noscript><p>Enable JavaScript to use the private, browser-only worksheet.</p></noscript>
<h3>Personalized services and institutional access</h3>
<p>Request research, customized workbooks, mentoring or individual advisory sessions. Schools, homeschool groups and counselors may inquire about individual or group services. Quotations reflect the requested work and individual circumstances; educational access arrangements may be considered privately. No checkout, secure document submission or automatic admission recommendations are enabled.</p>
<a class="btn" href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=Education%20pathway%20planning%20inquiry">Request an individual quotation</a>
<p class="small">An adult must review and send the inquiry. For students under 18, a parent or guardian must make contact. Do not attach private student records to the inquiry.</p>
<p><a href="graduate-planner.html#planning-products">Explore graduate and professional school products</a> · <a href="xgens.html">Explore XGENS</a> · <a href="schools.html">For schools and families</a></p>
</div></section>
''',script='<script src="education-pathways.js" defer></script>')

page("career-development.html","Career development · DIGIVATIONS COMMUNITIES","Multidisciplinary career and workforce-development conversations for early-career and established professionals.",
f'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS COMMUNITIES · Workforce development</p>
<h1>Build a career around what you can bring together.</h1>
<p class="lead">For early-career and established professionals who are navigating a transition, exploring a new field or connecting skills across disciplines.</p>
<a class="btn" href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=Career%20development%20inquiry">Request an adult conversation</a></div></header>
<section><div class="wrap">
<h2>From reflection to practical next steps</h2>
<div class="grid">
<div class="card dg"><b>Early-career professionals</b>Map your skills, interests and experience; identify questions and next steps for career exploration.</div>
<div class="card dg"><b>Established professionals</b>Explore a new direction, an interdisciplinary project, mentoring or a second chapter.</div>
<div class="card dg"><b>Teams and organisations</b>Discuss workforce development and the ways multidisciplinary collaboration can support innovation.</div>
</div>
{PILLARS}
<p>We bring STEM + ARTS + HUMANITIES + KINESTHETICS together without ranking one form of expertise above another. The first step is a conversation about fit and scope; outcomes and availability are not guaranteed.</p>
<p class="small">The inquiry link opens your email program. You must review and send the message yourself; no form data is transmitted from this page.</p>

</div></section>
<section id="professional-pathways"><div class="wrap">
<h2>Professional &amp; Innovation Pathways</h2>
<p>Explore career development, entrepreneurship, engineering, invention and intellectual property strategy, business development, institutional consulting and leadership. Inquiries may be considered by Dr. Steven Lee Berman according to scope and availability.</p>
<p><a href="{STEVEN_SITE}">Visit StevenLeeBerman.org — independent author and professional platform</a></p>
<div class="grid">
<div class="card dg"><b>High school, university and professional school students</b>Explore training, portfolios, internships, athletics, vocations and educational next steps.</div>
<div class="card dg"><b>Early-career professionals</b>Build an opportunity strategy, experience, skills and professional networks.</div>
<div class="card dg"><b>Established and senior professionals</b>Plan a new direction, leadership, projects, mentoring and collaborations.</div>
</div>
<h3>Build your individual professional profile</h3>
<p class="note">This worksheet is for adults, parents, guardians and counselors. Use general descriptions only; do not enter names, contact details, private records, confidential inventions, unpublished works or other sensitive information. Nothing is transmitted or saved by this website. Export before closing or reloading this page.</p>
<fieldset class="planner-fieldset"><legend>Professional background and aspirations</legend><div class="planner-form-grid" id="professional-profile-fields"></div></fieldset>
<h3>Choose a planning pathway</h3>
<p>Explore human and veterinary medicine, nursing and allied healthcare, life sciences and the full range of engineering disciplines, including materials science, alongside law (IP, entertainment, sports, corporate, M&A, finance, public and other practice areas) and finance careers, plus constitutional law, human rights, conservation, nonprofit leadership and real estate development. These are educational, career and industry planning services, not clinical, legal or investment advice or guarantees of licensure, admission or employment. Do not enter patient, animal-owner, privileged client or other confidential records.</p>
<div class="f"><label for="professional-pathway-choice">Pathway</label><select id="professional-pathway-choice"><option value="career">Career direction and transition</option><option value="innovation">Innovation, invention and entrepreneurship</option><option value="leadership">Leadership, consulting and institutional development</option><option value="athletics">Athletics and team pathways</option><option value="vocations">Vocations, trades and technical careers</option><option value="senior">Senior talent and project management</option><option value="human-medicine">Human medicine (MD, DO and physician pathways)</option><option value="veterinary">Veterinary medicine and animal health (DVM/VMD and related roles)</option><option value="nursing">Nursing and advanced practice (RN, LPN/LVN, NP/APRN)</option><option value="allied-health">Allied health, dental, pharmacy and rehabilitation professions</option><option value="health-industry">Healthcare, life sciences, biotech and medical technology industry</option><option value="materials">Materials science and engineering</option><option value="engineering">Engineering disciplines and applied technology</option><option value="engineering-leadership">Engineering research, design, manufacturing and innovation leadership</option><option value="law-general">Law, litigation and legal careers</option><option value="law-ip">Intellectual property, technology and innovation law</option><option value="law-entertainment">Entertainment, media, music and creative industries law</option><option value="law-corporate">Corporate, securities, mergers and acquisitions law</option><option value="law-finance">Banking, financial services, investment and finance law</option><option value="law-sports">Sports law and sports business</option><option value="law-public">Public law, government, environmental and human rights law</option><option value="law-operations">Legal operations, compliance and interdisciplinary legal careers</option><option value="finance-business">Finance, investment and corporate development</option><option value="constitutional-law">Constitutional law, civil liberties and constitutional governance</option><option value="environmental">Environmental law, sustainability and conservation</option><option value="nonprofit">Nonprofit law, philanthropy and social enterprise</option><option value="real-estate">Real estate law, development and built environments</option><option value="human-rights">Human rights, civil rights and international advocacy</option></select></div>
<div id="professional-pathway-rows"></div>
<div class="planner-tools"><button type="button" class="btn" id="professional-export">Export profile and Excel-compatible worksheet</button><button type="button" class="btn ghost planner-ghost" id="professional-clear">Clear worksheet</button></div>
<p id="professional-status" role="status" aria-live="polite" class="small"></p>
<h3>Personalized workbooks and advisory services</h3>
<p>Individuals, counselors and institutions may request customized opportunity research, strategic workbooks, mentoring and consultations. Quotations are individually determined by scope, time and circumstances; no checkout, secure submission, automatic research, licensing or engagement is enabled.</p>
<a class="btn" href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=Professional%20and%20innovation%20pathway%20inquiry">Request an individual quotation</a>
<p class="small">An adult must review and send the email. Do not attach confidential information. Research, dates and eligibility must be verified with the relevant organizations.</p>
<p><a href="creative-production.html#professional-pathways">Explore Music &amp; Creative Pathways</a> · <a href="college-guidance.html#education-pathways">Education pathways</a> · <a href="graduate-planner.html">Graduate and professional school planning</a> · <a href="innovation-consulting.html#talent-needs">Organizational talent and recruitment</a></p>
</div></section>''',script='<script src="professional-pathways.js" defer></script>')

page("innovation-consulting.html","Institutional innovation consulting · DIGIVATIONS COMMUNITIES","Institutional innovation consulting, incubator and collaboratory conversations for multidisciplinary research, education and new enterprises.",
f'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS COMMUNITIES · Accelerator · incubator · collaboratory</p>
<h1>Connect discovery to new possibilities.</h1>
<p class="lead">A collaboratory for institutions and multidisciplinary teams exploring how research, creativity and expertise can move toward new ventures, products, processes and educational paradigms.</p>
<a class="btn" href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=Institutional%20innovation%20consulting%20inquiry">Discuss an institutional inquiry</a></div></header>
<section><div class="wrap">
<h2>Areas to explore together</h2>
<div class="grid">
<div class="card dg"><b>Innovation pipelines</b>Map opportunities to translate knowledge and technology from research toward applications.</div>
<div class="card dg"><b>Accelerator and incubator design</b>Discuss structures that connect people, ideas, mentorship and potential new enterprises.</div>
<div class="card dg"><b>Cross-disciplinary collaborations</b>Bring academic, scientific, creative, business and community perspectives into a shared problem space.</div>
<div class="card dg"><b>Education and workforce futures</b>Explore learning and workforce approaches that connect disciplines to practical discovery.</div>
</div>
<h2 style="margin-top:30px">A balanced foundation</h2>
{PILLARS}
<p>Our framing gives STEM, arts, humanities and kinesthetics equal prominence. Any engagement begins with an adult conversation about institutional needs, scope, fit and authorization; no outcomes or availability are promised on this page.</p>
<p class="small">The email link opens your email program and requires you to review and send. No information is submitted automatically.</p>
</div></section>
<section id="talent-needs"><div class="wrap">
<h2>Organizational Talent &amp; Recruitment</h2>
<p>DIGIVATIONS COMMUNITIES connects lifelong talent development and institutional needs across education, industry, emerging technologies, manufacturing, athletics and creative arts. Schools, universities, companies, production teams, athletic organizations and clients can explore the skills, training and project capabilities they seek.</p>
<div class="grid">
<div class="card dg"><b>Education</b>School and university recruitment, programs, student development and transitions.</div>
<div class="card dg"><b>Industry and technology</b>Vocational, early-career, specialist and senior capabilities for innovation, manufacturing and project delivery.</div>
<div class="card dg"><b>Arts, entertainment and athletics</b>Music, theatre, film, television, casting, creative production, athletic teams and talent development.</div>
</div>
<h3>Prepare an organizational needs profile</h3>
<p>Healthcare systems, veterinary organizations, life sciences companies, engineering firms, research laboratories, manufacturers and universities may outline workforce, research, innovation and project needs. Use role-relevant information only; no patient, animal-owner or clinical records. Credentialed roles require independent verification and human decision-making.</p>
<p class="note">Use general, role-relevant information only. Do not enter names, contact details, applicant records, confidential business plans or sensitive information. This worksheet is local to your browser tab; nothing is uploaded or sent. Export before refreshing or closing.</p>
<fieldset class="planner-fieldset"><legend>Organizational opportunities and needs</legend><div class="planner-form-grid" id="professional-profile-fields"></div></fieldset>
<div class="f"><label for="professional-pathway-choice">Sector pathway</label><select id="professional-pathway-choice" data-mode="organization"><option value="education">Schools and universities</option><option value="industry">Industry, emerging technology and manufacturing</option><option value="arts">Music, theatre, film, television and casting</option><option value="sport">Athletic teams and organizations</option><option value="clients">Clients, project teams and talent management</option><option value="health-systems">Human healthcare organizations and medical institutions</option><option value="animal-health">Veterinary medicine, animal health and One Health organizations</option><option value="health-tech">Life sciences, pharma, biotech and medical device organizations</option><option value="eng-industry">Engineering, materials science and advanced manufacturing organizations</option><option value="legal-industry">Law firms, legal departments and legal service organizations</option><option value="finance-industry">Financial services, investment and corporate development organizations</option><option value="creative-sport-law">Entertainment, media, sports and intellectual property organizations</option><option value="environmental-organizations">Environmental, conservation and sustainability organizations</option><option value="nonprofit-organizations">Nonprofits, foundations and philanthropic institutions</option><option value="real-estate-organizations">Real estate, development and housing organizations</option><option value="rights-organizations">Human rights, civil liberties and constitutional governance institutions</option></select></div>
<div id="professional-pathway-rows"></div>
<div class="planner-tools"><button type="button" class="btn" id="professional-export">Export organization profile and worksheet</button><button type="button" class="btn ghost planner-ghost" id="professional-clear">Clear worksheet</button></div>
<p id="professional-status" role="status" aria-live="polite" class="small"></p>
<h3>Individual and institutional advisory services</h3>
<p>Discuss customized talent research across legal, financial, sports, entertainment, healthcare, engineering, environmental, nonprofit, real estate and human rights organizations, mentoring, recruitment consulting, introductions and project development. Any future placement or shared profile requires appropriate consent, role-specific access, human review and confirmed eligibility; no automated selection, placement or confidential submission is provided here.</p>
<a class="btn" href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=Organizational%20talent%20and%20project%20inquiry">Request an organizational consultation</a>
<p class="small">An authorized adult must review and send the email. Do not attach private records. Services are subject to scope, availability and individual agreement.</p>
<p><a href="career-development.html#professional-pathways">Professional pathways</a> · <a href="creative-production.html#professional-pathways">Music and creative pathways</a> · <a href="college-guidance.html#education-pathways">Education pathways</a></p>
</div></section>''',script='<script src="professional-pathways.js" defer></script>')

page("creative-production.html","Academic, creative and music production · DIGIVATIONS COMMUNITIES","Academic collaboration and creative services inquiries spanning music composition, production and multidisciplinary work.",
f'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS COMMUNITIES · Academic and creative services</p>
<h1>Make room for ideas across disciplines.</h1>
<p class="lead">Academic, creative and music inquiries for collaborators exploring composition, production, research and work that bridges fields.</p>
<a class="btn" href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=Academic%20and%20creative%20services%20inquiry">Discuss an adult inquiry</a></div></header>
<section><div class="wrap">
<h2>Possible collaboration areas</h2>
<p><a href="{SOUNDQUEST_SITE}">Visit Anne Deane Berman’s SoundQuest Studio</a></p>
<div class="grid">
<div class="card dg"><b>Academic collaboration</b>Explore interdisciplinary research, educational ideas and ways of sharing knowledge.</div>
<div class="card dg"><b>Music composition</b>Discuss original composition and creative collaboration, informed by the work of composer and educator Anne Deane Berman.</div>
<div class="card dg"><b>Music and creative production</b>Discuss production concepts and creative work across sound, media and other forms.</div>
</div>
{PILLARS}
<p>STEM + ARTS + HUMANITIES + KINESTHETICS belong in the same conversation. Each inquiry is considered individually; this page does not promise availability, representation, licensing or production services.</p>
<p class="small">The link opens your email program. No message is sent until you review and send it. Adults may inquire for themselves; parents and guardians make contact for anyone under 18.</p>

</div></section>
<section id="professional-pathways"><div class="wrap">
<h2>Music &amp; Creative Pathways</h2>
<p>Explore composition, performance, music and creative production, arts education, portfolios, residencies, grants, fellowships and interdisciplinary collaboration. Inquiries involving Anne Deane Berman, PhD, are subject to her independent professional consent and availability.</p>
<div class="grid">
<div class="card dg"><b>High school, university and professional school students</b>Explore training, portfolios, internships, athletics, vocations and educational next steps.</div>
<div class="card dg"><b>Early-career professionals</b>Build an opportunity strategy, experience, skills and professional networks.</div>
<div class="card dg"><b>Established and senior professionals</b>Plan a new direction, leadership, projects, mentoring and collaborations.</div>
</div>
<h3>Build your individual professional profile</h3>
<p class="note">This worksheet is for adults, parents, guardians and counselors. Use general descriptions only; do not enter names, contact details, private records, confidential inventions, unpublished works or other sensitive information. Nothing is transmitted or saved by this website. Export before closing or reloading this page.</p>
<fieldset class="planner-fieldset"><legend>Professional background and aspirations</legend><div class="planner-form-grid" id="professional-profile-fields"></div></fieldset>
<h3>Choose a planning pathway</h3>
<div class="f"><label for="professional-pathway-choice">Pathway</label><select id="professional-pathway-choice"><option value="music">Music composition and performance</option><option value="production">Creative production and interdisciplinary projects</option><option value="opportunity">Arts education, portfolios and professional opportunities</option><option value="screen">Theatre, film, television and casting pathways</option><option value="artslead">Creative leadership and project management</option></select></div>
<div id="professional-pathway-rows"></div>
<div class="planner-tools"><button type="button" class="btn" id="professional-export">Export profile and Excel-compatible worksheet</button><button type="button" class="btn ghost planner-ghost" id="professional-clear">Clear worksheet</button></div>
<p id="professional-status" role="status" aria-live="polite" class="small"></p>
<h3>Personalized workbooks and advisory services</h3>
<p>Individuals, counselors and institutions may request customized opportunity research, strategic workbooks, mentoring and consultations. Quotations are individually determined by scope, time and circumstances; no checkout, secure submission, automatic research, licensing or engagement is enabled.</p>
<a class="btn" href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=Music%20and%20creative%20pathway%20inquiry">Request an individual quotation</a>
<p class="small">An adult must review and send the email. Do not attach confidential information. Research, dates and eligibility must be verified with the relevant organizations.</p>
<p><a href="career-development.html#professional-pathways">Explore Professional &amp; Innovation Pathways</a> · <a href="college-guidance.html#education-pathways">Education pathways</a> · <a href="graduate-planner.html">Graduate and professional school planning</a> · <a href="innovation-consulting.html#talent-needs">Organizational talent and recruitment</a></p>
</div></section>''',script='<script src="professional-pathways.js" defer></script>')

planner_script = '<script src="application-planner.js" defer></script><script src="applicant-profile.js" defer></script>'
page("graduate-planner.html","Graduate and professional application planner · DIGIVATIONS COMMUNITIES","A free, browser-only planning workspace for organizing graduate and professional school applications, tasks and user-entered deadlines.",
'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS COMMUNITIES · Browser-only planning tool</p>
<h1>Graduate and professional application planner.</h1>
<p class="lead">Prepare your applicant profile, explore personalized workbooks and advisory services, and organize schools, applications, tasks and deadlines. Nothing is prefilled with school data or current deadlines.</p>
<a class="btn" href="#planning-products">Explore products and services</a>
<a class="btn" href="#applicant-profile">Prepare applicant profile</a>
<a class="btn" href="#planner">Start planning</a>
<a class="btn ghost" href="college-guidance.html">Planning guidance</a></div></header>
<section id="planning-products"><div class="wrap">
<h2>Graduate and professional school planning products and services</h2>
<p>For prospective law, graduate and professional school applicants, including human medicine (MD/DO), veterinary medicine (DVM/VMD), dentistry, pharmacy, nursing, allied health, engineering and materials science, their families, counselors, institutions and sponsors.</p>
<div class="grid">
<div class="card dg"><b>Independent planning workbook</b>Organize your academic profile, school research, application requirements, deadlines and funding options.</div>
<div class="card dg"><b>Personalized research workbook</b>Request an individually prepared strategy, with school and scholarship research, evidence planning and a roadmap reflecting your goals.</div>
<div class="card dg"><b>Individual advisory service</b>Discuss application strategy and professional direction. The scope and time commitment are agreed individually.</div>
<div class="card dg"><b>Counselor and institutional access</b>Explore purchase or sponsorship for one applicant or multiple students, with separate consent for access to applicant information.</div>
</div>
<p><a class="btn" href="applicant-strategy-example.xlsx" download>View sample Excel workbook</a></p>
<p class="small">The sample uses fictional information to illustrate the format. It does not contain researched admissions data or represent a completed advisory engagement.</p>
<h3>Individual quotations and educational accessibility</h3>
<p>Products and services are quoted according to the scope, professional time and individual circumstances. Independent or self-supporting applicants and families may inquire about educational access arrangements. Sponsors and institutions may request separate quotations. Please do not send financial records, academic records or personal documents through a general inquiry.</p>
<p>To discuss a purchase or service, use the existing adult inquiry route. No order, payment or secure profile submission is available through this page.</p>
<a class="btn" href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=Graduate%20and%20professional%20planning%20product%20or%20service%20inquiry">Request an individual quotation</a>
<p class="small">This link opens your email program. You review and send the message yourself. A purchaser does not automatically receive access to a student's profile.</p>
</div></section>
<section id="applicant-profile"><div class="wrap">
<h2>Personalized graduate and professional school planning</h2>
<p>Build a profile for law (JD, LLM and related programs), finance and business, medicine, veterinary medicine, nursing, dentistry, pharmacy, allied health, engineering, materials science or other graduate and professional programs. Use it to prepare a tailored research and application strategy with DIGIVATIONS.</p>
<p class="note">This preparation tool runs in your browser tab only. Nothing is uploaded or sent to DIGIVATIONS. Do not enter names, contact details, identity documents, transcripts or other sensitive records. Export before leaving. Secure submission and online purchases are not yet enabled.</p>
<fieldset class="planner-fieldset"><legend>Applicant profile</legend>
<div class="planner-form-grid" id="profile-fields"></div>
<div class="planner-tools">
<button type="button" class="btn" id="profile-template">Download blank Excel-compatible template</button>
<button type="button" class="btn" id="profile-export">Export completed profile (CSV)</button>
<button type="button" class="btn" id="profile-json">Export profile backup (JSON)</button>
<button type="button" class="btn" id="profile-strategy">Build strategy starter (CSV)</button>
<button type="button" class="btn ghost planner-ghost" id="profile-clear">Clear profile</button>
</div>
<div class="f"><label for="profile-file">Import your completed CSV template or JSON profile backup locally</label><input type="file" id="profile-file" accept=".csv,.json,text/csv,application/json"></div>
<p class="small" role="status" aria-live="polite" id="profile-status"></p>
</fieldset>
<h3>Personalized advisory service</h3>
<p>The completed profile can support a school comparison workbook, verified deadlines, funding options, evidence and writing plans, and an individual application roadmap. The downloadable strategy starter reflects your inputs but does not research institutions or predict admission. To discuss a confidential advisory engagement, use the existing adult inquiry route without attaching private records. A secure consent-based submission channel must be established before sending profiles.</p>
<noscript><p>Enable JavaScript to use the local profile and export tools.</p></noscript>
</div></section>
<section id="planner"><div class="wrap">
<h2>Your application plan</h2>
<p class="note">Your entries stay in this browser tab and are not saved to a server or browser storage. Closing or reloading this page erases your plan unless you export a JSON backup first. You can import the backup later. You can organize up to 250 applications and 200 tasks per application. Do not enter sensitive personal information. Verify every requirement and deadline directly with each program; dates are not automatically checked or guaranteed to be current.</p>
<div class="planner-tools" aria-label="Plan backup tools">
<button class="btn" id="export-plan" type="button">Export plan</button>
<button class="btn ghost planner-ghost" id="import-plan-button" type="button">Import plan</button>
<input id="import-plan-file" type="file" accept="application/json,.json" hidden>
<button class="btn ghost planner-ghost" id="clear-plan" type="button">Clear plan</button>
</div>
<p id="plan-summary" class="note" role="status" aria-live="polite"></p>
<p id="planner-status" class="small" role="status" aria-live="polite"></p>
<form id="application-form">
<fieldset class="planner-fieldset">
<legend id="application-form-title">Add a school and application</legend>
<div class="planner-form-grid">
<div class="f"><label for="school-name">School name</label><input id="school-name" name="schoolName" type="text" required maxlength="160"></div>
<div class="f"><label for="program-name">Program or department</label><input id="program-name" name="program" type="text" required maxlength="160"></div>
<div class="f"><label for="application-type">Application type</label><select id="application-type" name="type"><option value="graduate">Graduate school</option><option value="professional">Professional school</option></select></div>
<div class="f"><label for="application-status">Application status</label><select id="application-status" name="status"><option value="considering">Considering</option><option value="researching">Researching</option><option value="preparing">Preparing</option><option value="submitted">Submitted</option><option value="waiting">Waiting for a decision</option><option value="decided">Decision received</option></select></div>
<div class="f"><label for="application-deadline">Deadline you verified with the school</label><input id="application-deadline" name="deadline" type="date"></div>
<div class="f planner-wide"><label for="application-notes">Notes (avoid sensitive information)</label><textarea id="application-notes" name="notes" maxlength="1000"></textarea></div>
</div>
<button class="btn" id="save-application" type="submit">Add application</button>
<button class="btn ghost planner-ghost" id="cancel-edit" type="button" hidden>Cancel edit</button>
</fieldset>
</form>
<div class="planner-filters">
<div class="f"><label for="filter-status">Filter by application status</label><select id="filter-status"><option value="all">All statuses</option><option value="considering">Considering</option><option value="researching">Researching</option><option value="preparing">Preparing</option><option value="submitted">Submitted</option><option value="waiting">Waiting for a decision</option><option value="decided">Decision received</option></select></div>
<div class="f"><label for="filter-type">Filter by application type</label><select id="filter-type"><option value="all">All types</option><option value="graduate">Graduate school</option><option value="professional">Professional school</option></select></div>
<div class="f"><label for="filter-search">Search schools and programs</label><input id="filter-search" type="search" autocomplete="off"></div>
</div>
<div id="application-list" class="application-list" aria-live="polite"></div>
<p id="empty-plan" class="small">No applications yet. Add one above; no schools or deadlines are preloaded.</p>
</div></section>
<section><div class="wrap">
<h2>About this planner</h2>
<p>This tool runs entirely in your browser tab. It uses no account, analytics, tracking, external APIs, admissions data or browser storage. Export and import are initiated by you; the exported JSON file may contain private information, so store it securely and only import files you trust.</p>
<p>It is an organizational aid, not admissions advice. Always check application requirements and deadlines with the institution. DIGIVATIONS COMMUNITIES offers planning conversations for college students and graduate or professional school applicants.</p>
<p class="small">Adults may <a href="mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject=Graduate%20and%20professional%20planning%20inquiry">contact DIGIVATIONS</a> by email. The link opens your email program; you must review and send the message yourself. For anyone under 18, a parent or guardian must make contact.</p>
</div></section>''',script=planner_script)

# Additive media and giving pages use the existing public page renderer.
for spec in page_specs():
    page(*spec)

if "sitemap.xml" in BUILD_ONLY:
    sitemap_pages = (
        "index.html", "discovery/", "institute.html", "academies-and-camps.html",
        "xgens.html", "communities.html", "college-guidance.html", "graduate-planner.html",
        "career-development.html", "innovation-consulting.html", "creative-production.html",
        "playing-field.html", "schools.html", "about.html",
        "media-center.html", "giving-center.html",
    )
    entries = "\n".join(
        f"  <url><loc>{BASE_URL + ('/' if path == 'index.html' else '/' + path)}</loc></url>"
        for path in sitemap_pages
    )
    Path("sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + entries + "\n</urlset>\n",
        encoding="utf-8",
    )
if "robots.txt" in BUILD_ONLY:
    Path("robots.txt").write_text(f"Sitemap: {BASE_URL}/sitemap.xml\n", encoding="utf-8")

print("built")
