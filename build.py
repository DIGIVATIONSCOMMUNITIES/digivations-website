NAV=[("index.html","Home"),("discovery/","Why DIGIVATIONS?"),("institute.html","Institute"),("academies-and-camps.html","Academies & camps"),("xgens.html","XGENS"),("communities.html","Communities"),("playing-field.html","Playing Field of Life"),("schools.html","For schools"),("about.html","About")]
ADDR='DIGIVATIONS XGENS COMMUNITIES · 757 Warren Road, Suite 4988, Ithaca, NY 14850 · <a href="mailto:Dr.Steve@DIGIVATIONSXGENS.org">Dr.Steve@DIGIVATIONSXGENS.org</a>'
def page(fn,title,desc,body,extra_head="",script=""):
    nav="".join(f'<a class="n" href="{h}"{" aria-current=\"page\"" if h==fn else ""}>{l}</a>' for h,l in NAV)
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="site.css">
{extra_head}
</head>
<body>
<nav class="topnav" aria-label="Site"><div class="wrap"><a class="brand" href="index.html">DIGI<span>VATIONS</span></a>{nav}</div></nav>
{body}
<footer><div class="wrap">
<p>{ADDR}</p>
<p>DIGIVATIONS is a NASA award-winning 501(c)(3) education nonprofit. We correspond about youth programmes only with parents, guardians, educators and organisations, never directly with students.</p>
<p>Copyright © 2026 DIGIVATIONS XGENS COMMUNITIES. DIGIVATIONS is a trademark of Steven Lee Berman. All rights reserved.</p>
</div></footer>
{script}
</body>
</html>'''
    open(fn,"w").write(html)

PILLARS='<div class="pillars"><span class="pill">STEM</span><span class="pill">ARTS</span><span class="pill">HUMANITIES</span><span class="pill">KINESTHETICS</span></div>'
SUMMER_BLOCK='''<section><div class="wrap">
<h2>Summer 2027 academies and camps</h2>
<p>July 4 – August 14, 2027 · Ages 9–14 and 13–18 · Multiple summer sessions</p>
<p>Located steps from Cornell’s Cascadilla Gorge. Explore Cornell and experience the natural wonders of Ithaca and the Finger Lakes.</p>
<a class="poster" href="IMG_5383.png" aria-label="View the complete Summer 2027 poster at full resolution"><picture><source type="image/webp" srcset="summer-2027-960.webp 960w, summer-2027-1920.webp 1920w" sizes="(max-width: 1004px) calc(100vw - 44px), 960px"><img src="IMG_5383.png" width="3072" height="2048" alt="DIGIVATIONS Summer 2027 camps and academies: programme photographs, the Architecture of Discovery and the STEM, arts, humanities and kinesthetics curriculum."></picture></a>
<p class="small">Tap or click the poster to view it at full resolution.</p>
<a class="btn" href="https://digivationsacademiesandcamps.org">Register for Summer 2027</a>
</div></section>'''

# HOME
page("index.html","DIGIVATIONS · NASA award-winning education since 1998",
"DIGIVATIONS joins science, the arts, the humanities and movement. Institute, academies and camps, XGENS Communities and The Playing Field of Life.",
f'''<header class="hero"><div class="wrap">
<p class="eyebrow">NASA award-winning education nonprofit · since 1998</p>
<h1>Learning that joins science, the arts, the humanities and the body.</h1>
<p class="lead">DIGIVATIONS helps young people and the adults who teach them turn curiosity into real work, through a curriculum that brings STEM + ARTS + HUMANITIES + KINESTHETICS together.</p>
<a class="btn" href="schools.html">Bring DIGIVATIONS to your school</a><a class="btn ghost" href="playing-field.html">The Playing Field of Life for adults</a>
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
<section><div class="wrap">
<h2>Our programmes</h2>
<div class="grid">
<div class="card dg"><b>DIGIVATIONS Institute</b>The home of our NASA award-winning curriculum and of professional development for educators.<a class="more" href="institute.html">The Institute →</a></div>
<div class="card dg"><b>DIGIVATIONS academies and camps</b>Hands-on programmes for middle and high school students, now based in Ithaca, New York.<a class="more" href="academies-and-camps.html">Academies and camps →</a></div>
<div class="card dg"><b>DIGIVATIONS XGENS</b>A global Model UN programme and delegation, a 17 UN Sustainable Development Goals Institute, homeschool programming and courses.<a class="more" href="xgens.html">XGENS →</a></div>
<div class="card dg"><b>DIGIVATIONS COMMUNITIES</b>College and career advising, workforce development, and innovation pipeline consulting from bench to company, product and process.<a class="more" href="communities.html">Communities →</a></div>
<div class="card pfc"><b>The Playing Field of Life™</b>A 90-day programme for adults at a turning point, with a youth track for ages 12 to 18 offered through schools and families.<a class="more" href="playing-field.html">The Playing Field of Life →</a></div>
</div>
</div></section>
<section><div class="wrap">
<h2>For schools, districts and families</h2>
<p>We work with principals, teachers, counsellors, districts, BOCES, independent schools, parent associations and youth organisations to bring DIGIVATIONS programmes to students in grades 6 to 12.</p>
<a class="btn" href="schools.html">Start a conversation</a>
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
form_script='''<script>
var TO="Dr.Steve@DIGIVATIONSXGENS.org";
document.getElementById("sch").addEventListener("submit",function(e){e.preventDefault();var d=new FormData(e.target),l=[];d.forEach(function(v,k){l.push(k+": "+v)});
window.location.href="mailto:"+TO+"?subject="+encodeURIComponent("DIGIVATIONS school enquiry: "+(d.get("organisation")||""))+"&body="+encodeURIComponent(l.join("\\n\\n"));
document.getElementById("sent").textContent="Your email program should open with your enquiry ready to send. If nothing opens, please email "+TO+".";});
</script>'''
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
<p><button class="btn" type="submit">Send enquiry</button></p><p class="small" id="sent"></p>
</form>
</div></section>''',script=form_script)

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

# COMMUNITIES (new)
cscript='''<script>
var TO="Dr.Steve@DIGIVATIONSXGENS.org";
document.getElementById("cm").addEventListener("submit",function(e){e.preventDefault();var d=new FormData(e.target),l=[];d.forEach(function(v,k){l.push(k+": "+v)});
window.location.href="mailto:"+TO+"?subject="+encodeURIComponent("DIGIVATIONS COMMUNITIES: "+(d.get("name")||""))+"&body="+encodeURIComponent(l.join("\\n\\n"));
document.getElementById("csent").textContent="Your email program should open with your details ready to send. If nothing opens, please email "+TO+".";});
</script>'''
page("communities.html","DIGIVATIONS COMMUNITIES · Innovation pipeline, advising and workforce development","DIGIVATIONS COMMUNITIES connects people and organisations to enable new innovative thinking, products, businesses and educational paradigms. College and career advising, workforce development and innovation pipeline consulting.",
'''<header class="hero"><div class="wrap"><p class="eyebrow">DIGIVATIONS COMMUNITIES · DIGIVATIONSCOMMUNITIES.org</p>
<h1>Connecting people who might not otherwise meet, to create what none could alone.</h1>
<p class="lead">DIGIVATIONS COMMUNITIES is focused on innovation pipeline development as well as education and learning. Individuals and organisations connect with others they might not otherwise readily meet, to collaborate and open new opportunities, with access to business development, mentoring and other resources.</p>
<a class="btn" href="#join">Become a member</a><a class="btn ghost" href="#join">Make a tax-deductible donation</a></div></header>
<section><div class="wrap">
<h2>What Communities offers</h2>
<div class="grid">
<div class="card dg"><b>College and career advising</b>For students and their parents, from high school through college, graduate and professional school.</div>
<div class="card dg"><b>Workforce development and the future of work</b>For early-career and established professionals finding their next step.</div>
<div class="card dg"><b>Innovation pipeline consulting</b>Knowledge and technology translation from bench to company, product and process.</div>
</div>
<h3>Who we serve</h3>
<p>Students (and their parents) in high school, college and university, graduate and professional schools; faculty; and early-career and established professionals.</p>
<h3>Built on years of expertise</h3>
<p>Business, design thinking, economics, education, entrepreneurship, corporate and intellectual property law, organisational development, management, and advanced scientific research and technology development.</p>
<h3>Our driving mission</h3>
<p>To fluidly connect others to enable new innovative thinking, methods, products, processes and businesses, as well as new educational paradigms.</p>
</div></section>
<section id="join"><div class="wrap">
<h2>Become a founding member</h2>
<p>DIGIVATIONS COMMUNITIES is developing organically under the auspices of the DIGIVATIONS INSTITUTE 501(c)(3) educational nonprofit, supported by tax-deductible donations. Anyone who donates at least $50 will, in addition to their tax deduction, be considered a founding community member and offered a heavily discounted yearly subscription.</p>
<p>We invite you, at the very least, to explore our offerings and leave your information. We greatly appreciate a tax-deductible donation at any level, and a donation will ensure that we are in contact soon.</p>
<p class="note" data-placeholder="donation-link">[PLACEHOLDER: donation link to be added]</p>
<form id="cm">
<div class="f"><label for="cn">Name</label><input id="cn" type="text" name="name" required></div>
<div class="f"><label for="ce">Email</label><input id="ce" type="email" name="email" required></div>
<div class="f"><label for="cr">I am</label><select id="cr" name="role"><option>A parent of a high school student</option><option>A college, graduate or professional student</option><option>Faculty</option><option>An early-career professional</option><option>An established professional</option><option>An organisation or company</option></select></div>
<div class="f checks"><label style="font-weight:bold;color:var(--indigo)">Interested in</label>
<label><input type="checkbox" name="interest" value="College and career advising"> College and career advising</label>
<label><input type="checkbox" name="interest" value="Workforce development"> Workforce development and the future of work</label>
<label><input type="checkbox" name="interest" value="Innovation pipeline consulting"> Innovation pipeline consulting</label>
<label><input type="checkbox" name="interest" value="Founding membership"> Founding membership (donation of $50 or more)</label></div>
<div class="f"><label for="cmsg">Tell us about your interests</label><textarea id="cmsg" name="message"></textarea></div>
<p><button class="btn" type="submit">Send my information</button></p><p class="small" id="csent"></p>
</form>
<p class="small">Please do not submit information about anyone under 18; parents and guardians may write on their child’s behalf.</p>
<p style="margin-top:26px">Thank you for the opportunity to learn more about your interests.</p>
<p>All the best,<br><b>Drs. Steve and Anne Berman</b><br>Founders, DIGIVATIONS</p>
<p class="note">DIGIVATIONS’ mission since its inception, teaching more than 5,000 students and 2,000 educators: “Inspiring the Next Generation of Innovators, Mentors and Leaders.”</p>
</div></section>''',script=cscript)

print("built")
