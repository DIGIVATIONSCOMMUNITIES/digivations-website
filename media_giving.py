"""Draft-only organizational media and designated-fund page bodies.

Pure rendering, no provider, network, data collection, or live checkout.
Use only in an explicitly authorized isolated candidate. The existing site's
page() generator renders the common navigation, institutional footer, and CSS.
"""
from html import escape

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
{_card('Free newsletter', 'Planned Human Flourishing and Architecting Innovation editorial coverage, educational articles, program news and community perspectives.')}
{_card('Paid nonprofit subscriptions', 'Planned monthly and annual Reader, Practitioner and Founding Supporter options. Names, benefits and prices remain subject to review.')}
{_card('Podcast, video & interviews', 'Planned conversations and accessible transcripts featuring educators, artists, scientists and innovators.')}
</div>
<p><a href="{INQUIRY}DIGIVATIONS%20media%20guest%20or%20interview%20inquiry">Guest and interview inquiries</a> · <a href="{INQUIRY}DIGIVATIONS%20media%20sponsorship%20inquiry">Sponsorship inquiries</a></p>
<p><a class="btn" href="{ORGANIZATIONAL_INQUIRY}DIGIVATIONS%20newsletter%20interest">Ask about the newsletter</a> · <a href="{ORGANIZATIONAL_INQUIRY}DIGIVATIONS%20organizational%20media%20inquiry">Organizational media inquiries</a></p>
<p class="small">Adults may inquire by email. The newsletter inquiry opens your own email application; review and send the message yourself. It does not subscribe you to a list or create a payment. Please do not include confidential information.</p>
</section>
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
<p>Subscriptions support nonprofit educational activities. Charitable giving is a separate option. Paid subscriptions and purchases are not automatically charitable gifts. No payment services are enabled.</p>
<p><a class="btn" href="{GIVING_ROUTE}">Explore the Giving Center</a></p>
<p><a href="academies-and-camps.html">Academies &amp; camps</a> · <a href="communities.html">Communities</a></p>
</section></main>'''


def render_giving_body():
    funds = ''.join(_card(*f) for f in FUNDS)
    return _hero('DIGIVATIONS™ giving', 'Support the mission. Inspire discovery.',
                 'Explore the proposed designated funds for educational accessibility and interdisciplinary learning.') + f'''
<main id="main-content" class="wrap">
<section aria-labelledby="funds-title"><h2 id="funds-title">Proposed designated funds</h2>
<p class="note">Fund designations are under review. Donations, recurring gifts and sponsorships are not yet enabled.</p>
<div class="grid">{funds}</div></section>
<section aria-labelledby="support-title"><h2 id="support-title">Ways to support</h2><div class="grid">
{_card('One-time or recurring gifts', 'Planned suggested amounts and an optional other amount, once giving is authorized.')}
{_card('Institutional sponsorship', 'Planned separately reviewed support for educational programs and access.')}
{_card('Educational subscriptions', 'Organizational publication subscriptions are a separate form of nonprofit earned revenue, not automatically charitable gifts.')}
</div><p><a class="btn" href="{MEDIA_ROUTE}">Explore the media center</a></p>
<p><a href="academies-and-camps.html">Explore academies &amp; camps</a> · <a href="{INQUIRY}DIGIVATIONS%20giving%20or%20sponsorship%20inquiry">Giving and sponsorship inquiries</a></p><p class="small">Adults may inquire by email; no funds are accepted here.</p></section></main>'''


def page_specs():
    """Only additive routes; caller must explicitly approve generation and navigation."""
    return (
        (MEDIA_ROUTE, 'DIGIVATIONS™ Media & Knowledge Center | The Architecture of Discovery™',
         'The proposed organizational publication, podcast and educational media program.', render_media_body()),
        (GIVING_ROUTE, 'DIGIVATIONS™ Giving Center',
         'Proposed designated educational funds and ways to support DIGIVATIONS.', render_giving_body()),
    )
