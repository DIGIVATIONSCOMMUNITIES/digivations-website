"""Static organizational media, membership planning and hosted giving links.
No local checkout, data collection, or provider API calls.
"""
from html import escape
import json
import re
from pathlib import Path

PROVIDER_PATTERNS = {
    "paypal": r"https://www\.paypal\.com/donate/\?hosted_button_id=[A-Za-z0-9]+",
    "givebutter": r"https://givebutter\.com/[A-Za-z0-9][A-Za-z0-9-]*",
}

def load_giving_links():
    config = json.loads(Path(__file__).with_name("giving-links.json").read_text(encoding="utf-8"))
    if set(config) != set(PROVIDER_PATTERNS):
        raise ValueError("Unexpected donation provider")
    for provider, entry in config.items():
        if set(entry) != {"enabled", "url"} or type(entry["enabled"]) is not bool:
            raise ValueError("Invalid provider configuration")
        if entry["enabled"]:
            if not isinstance(entry["url"], str) or not re.fullmatch(PROVIDER_PATTERNS[provider], entry["url"]):
                raise ValueError("Invalid official donation URL")
        elif entry["url"] is not None:
            raise ValueError("Disabled donation providers must not have public URLs")
    return config

def donation_ctas():
    config = load_giving_links()
    labels = {"paypal": "Donate securely with PayPal", "givebutter": "Donate with Givebutter"}
    return " ".join(
        f'<a class="btn" href="{escape(entry["url"], quote=True)}" data-metrics-event="giving_link_click" rel="noreferrer">{labels[provider]}</a>'
        for provider, entry in config.items() if entry["enabled"]
    ) or '<a class="btn" href="giving-center.html#support-title">Giving inquiries</a>'


FUNDS = (
    ('Student Scholarship Fund', 'educational accessibility'),
    ('Music & Creative Expression Fund', 'composition, performance, music education and interdisciplinary collaborations'),
    ('Arts & Cultural Discovery Fund', 'visual arts, theatre, film, interactive media and artistic expression'),
    ('Humanities & Human Understanding Fund', 'literature, philosophy, history, ethics and cultural understanding'),
    ('Science & Technology Innovation Fund', 'STEM, AI, quantum computing and engineering'),
    ('Global Citizenship & Diplomacy Fund', 'XGENS, international education and positive social change'),
    ('Kinesthetics & Experiential Learning Fund', 'movement, nature, exploration and experiential education'),
    ('Architecture of Discovery™ Fund', 'integrated interdisciplinary educational innovation'),
    ('Educational Infrastructure Fund', 'learning environments, facilities and equipment'),
)

MEDIA_ROUTE = 'media-center.html'
GIVING_ROUTE = 'giving-center.html'
STEVEN_SITE = 'https://stevenleeberman.org/'
SUBSTACK_SITE = 'https://drstevenleeberman.substack.com/'
SOUNDQUEST_SITE = 'https://www.digivationsacademiesandcamps.org/innovativemusic.html'

INQUIRY = 'mailto:Dr.Steve@DIGIVATIONSXGENS.org?subject='
ORGANIZATIONAL_INQUIRY = 'mailto:DIGIVATIONSCOMMUNITIES@gmail.com?subject='

def related_platforms():
    return f'''<section aria-labelledby="related-platforms"><h2 id="related-platforms">Explore related work</h2>
<div class="grid">
<article class="card"><h3>Steven Lee Berman</h3><p>Independent author and professional platform.</p><a class="more" href="{STEVEN_SITE}">StevenLeeBerman.org</a></article>
<article class="card"><h3>Anne Deane Berman — SoundQuest Studio</h3><p>Explore music, composition, science, storytelling and creative technologies through Anne's SoundQuest educational program.</p><a class="more" href="{SOUNDQUEST_SITE}">Explore SoundQuest Studio</a></article>
</div><p>These are distinct from the DIGIVATIONS organizational publication. No subscriber records, accounts, publishing rights or materials are transferred between platforms.</p></section>'''



def _card(title, description):
    return f'<article class="card"><h3>{escape(title)}</h3><p>{escape(description)}</p></article>'


def _hero(label, heading, summary):
    return f'''<header class="hero"><div class="wrap"><p class="eyebrow">{escape(label)}</p>
<h1>{escape(heading)}</h1><p class="lead">{escape(summary)}</p>
<div class="pillars"><span class="pill">STEM</span><span class="pill">ARTS</span><span class="pill">HUMANITIES</span><span class="pill">KINESTHETICS</span></div></div></header>'''


def render_media_body():
    topics = (
        ('Education & discovery', 'Interdisciplinary learning, educational innovation, mentorship and access.'),
        ('Science & technology', 'Science, engineering, AI, mathematics and responsible innovation.'),
        ('Music, arts & humanities', 'Composition, creative expression, literature, philosophy and culture.'),
        ('Kinesthetics & experiential learning', 'Movement, exploration, nature and learning through experience.'),
        ('Global citizenship & entrepreneurship', 'Diplomacy, collaboration and thoughtful leadership.'),
    )
    return _hero('DIGIVATIONS™ media', 'Media & Knowledge Center',
                 'The Architecture of Discovery™: a 360° perspective on education, innovation, creativity and human flourishing.') + f'''
<main id="main-content" class="wrap">
<section aria-labelledby="publication-title"><h2 id="publication-title">Organizational publication</h2>
<p class="note">Explore the founder’s Substack publication. The DIGIVATIONS organizational newsletter, podcast, video interviews and paid subscription plans are in development.</p>
<p><a class="btn" href="{SUBSTACK_SITE}" data-metrics-event="newsletter_link_click" rel="noreferrer">Visit Dr. Steven Lee Berman on Substack</a></p>
<div class="grid">
{_card('Free newsletter', 'Planned organizational free access: two selected new articles per month and previews. The founder’s existing Substack can be explored now.')}
{_card('Premium Substack — planned', 'Proposed introductory price of $5 per month for the first six months, then $10 per month. Not yet available for purchase; full access and provider terms must be verified before activation.')}
{_card('Podcast, video & interviews', 'Planned conversations and accessible transcripts featuring educators, artists, scientists and innovators.')}
</div>
<p><a href="{INQUIRY}DIGIVATIONS%20media%20guest%20or%20interview%20inquiry">Guest and interview inquiries</a> · <a href="{INQUIRY}DIGIVATIONS%20media%20sponsorship%20inquiry">Sponsorship inquiries</a></p>
<p><a class="btn" href="{ORGANIZATIONAL_INQUIRY}DIGIVATIONS%20newsletter%20interest">Ask about the newsletter</a> · <a href="{ORGANIZATIONAL_INQUIRY}DIGIVATIONS%20organizational%20media%20inquiry">Organizational media inquiries</a></p>
<p class="small">Adults may inquire by email. The newsletter inquiry opens your own email application; review and send the message yourself. It does not subscribe you to a list or create a payment. Please do not include confidential information.</p>
</section>
<section id="membership" aria-labelledby="membership-title"><h2 id="membership-title">DIGIVATIONS community membership</h2>
<p>Explore our planned annual membership options. Enrollment, payment and entitlement activation are not yet available; these are approved planning prices, not checkout offers.</p>
<div class="grid">
{_card('General — $100/year', 'Community membership and general engagement opportunities.')}
{_card('Professional — $250/year', 'Planned professional community and development opportunities.')}
{_card('Institutional & Leadership — $1,875/year', 'Planned institutional engagement and leadership opportunities.')}
</div>
<p><strong>Planned $125 supporter option:</strong> a one-time contribution with benefits, including one year of General membership and premium Substack access, subject to confirmed benefit values, receipt treatment and fulfillment. Not yet available. An ordinary donation does not enroll you in membership or unlock premium access.</p>
<p><a class="btn" href="{ORGANIZATIONAL_INQUIRY}DIGIVATIONS%20membership%20interest">Ask about membership</a> <a href="{GIVING_ROUTE}">Make a separate charitable gift</a></p></section>
<section aria-labelledby="topics-title"><h2 id="topics-title">Editorial focus</h2><div class="grid">{''.join(_card(*t) for t in topics)}</div></section>
<section id="publications" aria-labelledby="publications-title"><h2 id="publications-title">Books, journals & educational resources</h2>
<p>Publication and product concepts in development. Availability, release dates and access terms are not yet established. No unpublished manuscripts are provided.</p>
<div class="grid">
{_card('The Architect of Innovation & Discovery™', 'Publication in development exploring the architecture of innovation and discovery.')}
{_card('The Act of Human Flourishing™', 'Publication in development exploring individual and collective flourishing.')}
{_card('Reader Journal', 'Companion reflection resource.')}
{_card('Practitioner Journal', 'Resource for applying ideas and practices.')}
{_card('Companion Workbook', 'Guided planning and reflection resource.')}
{_card('The Playing Field of Life™', 'Explore the existing adult learning framework.')}
</div><p><a href="playing-field.html">The Playing Field of Life</a> · <a href="graduate-planner.html#planning-products">Educational planning products</a></p>
<p><a href="{INQUIRY}Publication%20speaking%20or%20rights%20inquiry">Publication, speaking and rights inquiries</a></p>
</section>
{related_platforms()}
<section aria-labelledby="support-title"><h2 id="support-title">Support educational opportunity</h2>
<p>Charitable giving is available through our Giving Center. Membership fees, paid subscriptions and purchases are separate from ordinary gifts and are not automatically charitable gifts.</p>
<p><a class="btn" href="{GIVING_ROUTE}">Explore the Giving Center</a></p>
<p><a href="academies-and-camps.html">Academies &amp; camps</a> · <a href="communities.html">Communities</a></p>
</section></main>'''


def render_giving_body():
    funds = ''.join(_card(*f) for f in FUNDS)
    return _hero('DIGIVATIONS™ giving', 'Support the mission. Inspire discovery.',
                 'Support NASA award-winning DIGIVATIONS ACADEMIES & CAMPS, educational access, and opportunities for young innovators.') + f'''
<main id="main-content" class="wrap">
<section aria-labelledby="donate-title"><h2 id="donate-title">Give to DIGIVATIONS ACADEMIES &amp; CAMPS</h2>
<div class="grid"><article class="card">
<p>Founded in 1998, DIGIVATIONS advances human flourishing through discovery, creativity, and interdisciplinary learning. Your gift supports our nonprofit educational mission, scholarships and opportunities for young innovators.</p>
<p><strong>Suggested gifts:</strong> $1, $10, $25, $50, $100, or an amount of your choice. You may enter a custom amount on the hosted donation page.</p>
<p>{donation_ctas()}</p>
<p class="small">The secure hosted page identifies our nonprofit as DIGIVATIONS CAMP DEMIGOD INSTITUTE, a 501(c)(3) organization. A gift is separate from tuition, subscriptions and membership; it does not automatically confer benefits. Donate only through the official hosted page; we do not collect payment information on this website.</p>
</article><figure class="card" style="margin:0"><img src="takoda-humanity-challenge.jpeg" width="808" height="1080" style="max-width:100%;height:auto;display:block" alt="Takoda · DIGIVATIONS XGENS Humanity Challenge artwork: collaborative, empathetic, resilient, spirited, wise."><figcaption><strong>Takoda · DIGIVATIONS XGENS Humanity Challenge</strong><br>Collaborative · Empathetic · Resilient · Spirited · Wise</figcaption></figure></div>
</section>
<section aria-labelledby="funds-title"><h2 id="funds-title">Proposed designated funds</h2>
<p class="note">Fund designations and sponsorship arrangements are under review. The hosted general donation link does not automatically designate a gift to a specific fund.</p>
<div class="grid">{funds}</div></section>
<section aria-labelledby="support-title"><h2 id="support-title">Ways to support</h2><div class="grid">
{_card('One-time or recurring gifts', 'Choose the gift amount on the official hosted page. Available recurring options are shown by the provider.')}
{_card('Institutional sponsorship', 'Planned separately reviewed support for educational programs and access.')}
{_card('Educational subscriptions', 'Organizational publication subscriptions are a separate form of nonprofit earned revenue, not automatically charitable gifts.')}
</div><p><a class="btn" href="{MEDIA_ROUTE}">Explore the media center</a></p>
<p><a href="academies-and-camps.html">Explore academies &amp; camps</a> · <a href="{INQUIRY}DIGIVATIONS%20giving%20or%20sponsorship%20inquiry">Giving and sponsorship inquiries</a></p><p class="small">Adults may inquire by email. Gifts are made on the external hosted donation page, not this website.</p></section></main>'''


def page_specs():
    """Only additive routes; caller must explicitly approve generation and navigation."""
    return (
        (MEDIA_ROUTE, 'DIGIVATIONS™ Media & Knowledge Center | The Architecture of Discovery™',
         'The proposed organizational publication, podcast and educational media program.', render_media_body()),
        (GIVING_ROUTE, 'DIGIVATIONS™ Giving Center',
         'Support nonprofit education through secure hosted gifts and learn about proposed designated funds.', render_giving_body()),
    )
