import os, json, html, datetime, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from posts_a import A
from posts_b import B
from data_new import *
BASE = os.environ.get("SITE_BASE", "https://toprmrproducer.github.io/spressxai-site").rstrip("/")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PUB = os.path.join(ROOT, "public")
E = html.escape
CALL = "https://calendly.com/ayannaayak/30min"; WA = "https://wa.me/918389848615"
today = datetime.date.today().isoformat()
IMGS = json.load(open(os.path.join(ROOT, "tools", "images.json")))
INTRO = {"Clinics":"Patients call when they are worried, busy or both. A clinic that picks up fast and books clearly earns trust before the first hello.","Coaching":"Admission season is a flood of calls, and most land when your team is mid-class. Every missed ring is a student who tried the next centre.","Real estate":"Property leads go cold in hours, not days. The agent who answers first and books the visit usually wins the conversation.","Restaurants":"Bookings, orders and menu questions arrive at the worst time: the dinner rush. Automation covers the phone so your team covers the tables.","Salons and spas":"Your hands are busy with a client, so the phone rings out. Bookings are lost between the foils and the blow-dryer.","Hotels and homestays":"Travellers message several places at once and book with whoever replies first. Speed and a warm tone decide a lot.","Schools and colleges":"Parents and students ask the same questions every season. Answer them once, well, and let automation repeat it.","Gyms and studios":"Most people decide to join on a motivated evening, then lose the nerve by morning. Fast replies catch them in time.","Professional services":"Your time is the product. Every call spent on repeat questions is time away from paid work.","Home services":"When something breaks, people call the first number that picks up. If you are on a ladder, that is not you.","AI voice basics":"AI phone agents sound mysterious until you see how simple the job really is. Here is the plain-English version."}
HOW = ("SpressXAI builds voice agents that speak Bengali, Hindi and English, and WhatsApp automation that works alongside them. We start with one job, test it with realistic calls, and connect it to the calendar or inbox your team already uses. If a caller needs a person, the agent hands over with the details so nobody repeats themselves.")
def slug_cat(c): return c.lower().replace(" and ", "-").replace(" ", "-")
# ---------- posts ----------
base = [p for p in A + B if not (p[1].startswith("small-") and p[1] != "small-clinic-ai-getting-started" or p[1] in ("whatsapp-vs-voice-agent",))]
base = [p for p in A + B if p[1] not in {x[1] for x in A + B if x[1].startswith("small-") or x[1] == "whatsapp-vs-voice-agent"}]
assert len(base) == 100
POSTS = []  # dict: cat, slug, title, ans, tips, kind, city, prefs, body(optional)
for (c, s, t, a, tips) in base:
    POSTS.append(dict(cat=c, slug=s, title=t, ans=a, tips=tips, city=None, kind="guide", prefs=[]))
catbase = {}
for p in POSTS: catbase.setdefault(p["cat"], []).append(p)
for (svc, place, title) in EXACT:
    S = SERVICES[svc]; cf = CITIES[place]
    POSTS.append(dict(cat="Locations", slug=title.lower().replace(" ", "-"), title=title + ": what to look for", ans=f"The best {S['name'] if S['name'].startswith('AI') else S['name'].lower()} {cf['short']} is the one that fits your business, speaks your customers' language and is tested before it goes live. Here is a plain checklist, and where SpressXAI fits.",
        tips=S["crit"][:5], city=place, kind="exact", svc=svc, prefs={"voice":["voice","hero"],"receptionist":["reception","voice"],"web":["website","hero"],"auto":["workflow","dashboard"]}[svc]))
ci = 0
for place, keys in PAIRS.items():
    cf = CITIES[place]; ci += 1
    for k, key in enumerate(keys):
        cat, noun, tt, aa, ang, prefs = V[key]
        where = cf["short"] if place != "West Bengal" else "across West Bengal"
        if key in ("websites", "whatsapp"):
            tips = (WEB_TIPS if key == "websites" else WA_TIPS)[(ci + k) % 3]
        else:
            pool = catbase[cat]; tips = [pool[(ci + k + j * 3) % len(pool)]["tips"][j % 3] for j in range(3)]
        POSTS.append(dict(cat="Locations", slug=f"{key}-{'in-' if place!='West Bengal' else 'across-'}{cf['slug']}".replace("across-west-bengal","across-west-bengal"), title=tt.format(c=where), ans=aa.format(c=where), tips=tips, city=place, kind="local", angle=ang.format(c=where), noun=noun, prefs=prefs))
assert len(POSTS) == 200, len(POSTS)
assert len({p["slug"] for p in POSTS}) == 200
# ---------- image assignment ----------
rnd = random.Random(11)
pools = {}
for im in IMGS: pools.setdefault(im["folder"], []).append(im)
for v in pools.values(): rnd.shuffle(v)
byid = {i["id"]: i for i in IMGS}
home_ids = {"SX-001", "SX-002", "SX-003", "SX-004", "SX-005", "SX-006", "SX-007", "SX-016"}
for p in POSTS:
    pr = list(p["prefs"]) + [f for f in sorted(pools, key=lambda f: -len(pools[f]))]
    for f in pr:
        if pools.get(f): p["img"] = pools[f].pop(); break
assert all("img" in p for p in POSTS)
for p in POSTS:
    p["imgid"] = p["img"]["id"]; p["alt"] = "Pixel art illustration: " + p["img"]["alt"].lower()
bycat = {}
for p in POSTS: bycat.setdefault(p["cat"], []).append(p)
# ---------- helpers ----------
def head(title, desc, canon, up, og=None, ld=None, extra=""):
    ogi = f'<meta property="og:image" content="{BASE}/{og}"><meta name="twitter:card" content="summary_large_image">' if og else ""
    ldj = f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:type" content="website">{ogi}<link rel="icon" href="{up}brand/favicon.png"><link rel="preload" as="font" type="font/woff2" crossorigin href="{up}brand/InstrumentSerif-400-normal.woff2"><link rel="stylesheet" href="{up}site.css">{ldj}{extra}<script>document.documentElement.classList.add("js")</script></head><body>'''
def nav(up):
    return f'''<a class="skip" href="#main">Skip to content</a><header class="mast"><a class="brand" href="{up}index.html"><img src="{up}brand/wordmark.png" alt="SpressXAI home" width="1100" height="221"></a><nav aria-label="Primary"><a href="{up}index.html#services">Services</a><a href="{up}index.html#industries">Industries</a><a href="{up}locations/">Locations</a><a href="{up}blog/">Blog</a></nav><a class="mast-cta" href="{CALL}">Book a call <span aria-hidden="true">↗</span></a></header>'''
def foot(up):
    cities = "".join(f'<a href="{up}locations/{c["slug"]}/">{n}</a>' for n, c in CITIES.items())
    return f'''<footer class="footer"><div class="wrap"><div><a href="{up}index.html"><img src="{up}brand/wordmark.png" alt="SpressXAI" width="1100" height="221"></a><p>AI voice agents, WhatsApp automation and websites for businesses across West Bengal.</p></div><div><h4>Where we work</h4>{cities}</div><div><h4>Explore</h4><a href="{up}blog/">All guides</a><a href="{up}index.html#services">Services</a><a href="{up}index.html#how">How it works</a><a href="https://spressxai.com/pricing">Pricing</a></div><div><h4>Talk to us</h4><a href="{CALL}">Book a call</a><a href="{WA}">WhatsApp</a><a href="mailto:ayan@spressxai.com">ayan@spressxai.com</a></div></div></footer><script src="{up}site.js" defer></script></body></html>'''
def write(path, content):
    path = os.path.join(PUB, path); os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w").write(content)
def pcard(p, up):
    return f'<a class="pcard rv" href="{up}blog/{p["slug"]}/"><img loading="lazy" width="640" height="360" src="{up}art/gallery/{p["imgid"]}.webp" alt="{E(p["alt"])}"><span>{E(p["city"] or p["cat"])}</span><h3>{E(p["title"])}</h3></a>'
FAQ2 = [("Can my team take over when needed?", "Yes. You set the rules for when the agent hands over, and the caller's details go with them so nobody starts again."), ("How do I try this for my business?", "Book a short call. We will pick the smallest useful version and test it with real calls before anything goes live.")]
urls = [BASE + "/", BASE + "/blog/", BASE + "/locations/"]
# ---------- post pages ----------
for p in POSTS:
    c = p["cat"]; t = p["title"]
    if p["kind"] == "guide": intro = f"<p>{E(INTRO[c])}</p><h2>Why it matters</h2><p>People rarely wait. If nobody answers, they try the next name on the list (and they usually do not call back).</p><p>The fix is not working longer hours. It is making sure every call and message gets a useful reply, every time.</p>"
    elif p["kind"] == "local":
        cf = CITIES[p["city"]]; intro = f"<p>{E(cf['fact'])}</p><h2>Why it matters for {E(p['noun'])}</h2><p>{E(p['angle'])}</p><p>The fix is not working longer hours. It is making sure every call and message gets a useful reply, every time.</p>"
    else:
        cf = CITIES[p["city"]]; S = SERVICES[p["svc"]]
        intro = f"<p>{E(cf['fact'])}</p><h2>Be careful with \"best\"</h2><p>Every agency says it is the best (hey, it is the first thing on the website). A better test is whether it fits how your customers actually reach you. Here is the checklist we would use ourselves.</p>"
    sec = "".join(f"<h2>{i+1}. {E(h)}</h2><p>{E(x)}</p>" for i, (h, x) in enumerate(p["tips"]))
    where_line = f" in {p['city']}" if p["city"] and p["city"] != "West Bengal" else (" across West Bengal" if p["city"] else "")
    how = f"<h2>How SpressXAI helps{E(where_line)}</h2><p>{E(HOW)}</p>"
    faq = [(t, p["ans"])] + FAQ2
    rel = [q for q in bycat[c] if q["slug"] != p["slug"]][:3] if p["kind"] != "guide" or True else []
    if p["city"]: rel = [q for q in bycat["Locations"] if q["city"] == p["city"] and q["slug"] != p["slug"]][:3]
    canon = f"{BASE}/blog/{p['slug']}/"
    ld = [{"@context":"https://schema.org","@type":"Article","headline":t,"description":p["ans"],"datePublished":today,"image":f"{BASE}/art/posts/{p['imgid']}.webp","author":{"@type":"Person","name":"Ayan Nayak"},"publisher":{"@type":"Organization","name":"SpressXAI"},"mainEntityOfPage":canon},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in faq]}]
    crumbs = f'<a href="../">Blog</a> / ' + (f'<a href="../../locations/{CITIES[p["city"]]["slug"]}/">{E(p["city"])}</a>' if p["city"] else E(c))
    doc = head(f"{t} | SpressXAI", p["ans"][:155], canon, "../../", f"art/posts/{p['imgid']}.webp", ld) + nav("../../") + f'''<main id="main" class="wrap post-wrap"><article class="post"><p class="crumbs">{crumbs}</p><h1>{E(t)}</h1><figure class="post-hero"><img width="1200" height="675" src="../../art/posts/{p['imgid']}.webp" alt="{E(p['alt'])}"></figure><p class="lede"><strong>Short answer:</strong> {E(p['ans'])}</p>{intro}{sec}{how}<div class="callout"><p>Want this set up for your business? Tell us what callers usually ask and we will start there.</p><a class="button" href="{CALL}">Book a call <span aria-hidden="true">↗</span></a></div><h2>Quick questions</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(a)}</p>" for q, a in faq)}<h2>Keep reading</h2><ul class="related">{"".join(f'<li><a href="../{r["slug"]}/">{E(r["title"])}</a></li>' for r in rel)}</ul></article></main>''' + foot("../../")
    write(f"blog/{p['slug']}/index.html", doc); urls.append(canon)
# ---------- blog index ----------
order = [k for k in bycat if k != "Locations"] + ["Locations"]
chips = "".join(f'<a href="#{slug_cat(k)}">{E(k)}</a>' for k in order)
groups = "".join(f'<div class="group" id="{slug_cat(k)}"><h2>{E(k)}</h2><div class="pgrid">{"".join(pcard(p, "../") for p in bycat[k])}</div></div>' for k in order)
write("blog/index.html", head("SpressXAI Blog: AI voice agents, WhatsApp and websites for West Bengal", "200 plain-English guides on AI voice agents, AI receptionists, WhatsApp automation and websites for businesses in Kolkata, Medinipur, Siliguri, Howrah, Durgapur, Asansol, Haldia and across West Bengal.", BASE + "/blog/", "../", "art/SX-001.webp", {"@context":"https://schema.org","@type":"Blog","name":"SpressXAI Blog"}) + nav("../") + f'<main id="main" class="wrap"><div class="pagehead"><p class="eyebrow"><i></i> Blog</p><h1>Guides for busy local businesses</h1><p>200 plain-English answers on voice agents, WhatsApp and websites, by industry and by city.</p><div class="chips">{chips}</div></div>{groups}<div style="height:100px"></div></main>' + foot("../"))
# ---------- location hubs ----------
loc_cards = ""
for n, cf in CITIES.items():
    ps = [p for p in POSTS if p["city"] == n]; cover = ps[0]
    loc_cards += f'<a class="city rv" href="{cf["slug"]}/"><img loading="lazy" src="../art/gallery/{cover["imgid"]}.webp" alt="{E(cover["alt"])}"><div><h3>{n}</h3><span>{len(ps)} guides</span></div></a>'
    hub = head(f"AI voice agents, automation and websites {cf['short']} | SpressXAI", f"Guides and services for businesses {cf['short']}: AI voice agents, AI receptionists, WhatsApp automation and websites.", f"{BASE}/locations/{cf['slug']}/", "../../", f"art/posts/{cover['imgid']}.webp") + nav("../../") + f'<main id="main" class="wrap"><div class="pagehead"><p class="eyebrow"><i></i> {n}</p><h1>AI voice agents and automation {E(cf["short"])}</h1><p>{E(cf["fact"])}</p><div class="actions" style="margin-top:26px"><a class="button big" href="{CALL}">Book a call <span aria-hidden="true">↗</span></a></div></div><div class="group"><div class="pgrid">{"".join(pcard(p, "../../") for p in ps)}</div></div><div style="height:100px"></div></main>' + foot("../../")
    write(f"locations/{cf['slug']}/index.html", hub); urls.append(f"{BASE}/locations/{cf['slug']}/")
write("locations/index.html", head("Where we work in West Bengal | SpressXAI", "SpressXAI works with businesses in Kolkata, Medinipur, Siliguri, Howrah, Durgapur, Asansol, Haldia and across West Bengal.", BASE + "/locations/", "../", "art/SX-001.webp") + nav("../") + f'<main id="main" class="wrap"><div class="pagehead"><p class="eyebrow"><i></i> Locations</p><h1>Where we work</h1><p>Voice agents, WhatsApp automation and websites for businesses across West Bengal.</p></div><div class="city-grid" style="padding-bottom:100px">{loc_cards}</div></main>' + foot("../"))
# ---------- home ----------
def first(cat): return next(p for p in POSTS if p["cat"] == cat)
inds = "".join(f'<a class="ind rv" href="blog/#{slug_cat(k)}"><img loading="lazy" width="640" height="480" src="art/gallery/{first(k)["imgid"]}.webp" alt="{E(first(k)["alt"])}"><div><h3>{k}</h3><span>{len(bycat[k])} guides</span></div></a>' for k in order if k not in ("Locations",))
cityc = "".join(f'<a class="city rv" href="locations/{cf["slug"]}/"><img loading="lazy" src="art/gallery/{[p for p in POSTS if p["city"]==n][0]["imgid"]}.webp" alt="{n} pixel art illustration"><div><h3>{n}</h3><span>Explore {n}</span></div></a>' for n, cf in CITIES.items())
latest = "".join(pcard(p, "") for p in [q for q in POSTS if q["kind"] == "exact"][:6])
tick = "".join(f"<span>{n}</span>" for n in list(CITIES) + ["Voice agents", "WhatsApp", "Websites", "Automation"])
home_ld = {"@context":"https://schema.org","@type":"ProfessionalService","name":"SpressXAI","url":BASE+"/","description":"AI voice agents, WhatsApp automation and websites for West Bengal businesses.","areaServed":list(CITIES),"founder":{"@type":"Person","name":"Ayan Nayak"}}
HOMEFAQ = [("Can the agent speak Bengali and Hindi?","Yes. SpressXAI builds voice agents in Bengali, Hindi and English. We test the relevant language with realistic calls before rollout."),("Can my team take over?","Yes. We set rules for when an agent should hand off. Agree on what the AI can answer and how urgent or unclear requests reach the right person."),("Which cities do you work in?","Kolkata, Medinipur, Siliguri, Howrah, Durgapur, Asansol, Haldia and across West Bengal."),("What does it cost?","It depends on scope and usage. See the <a href=\"https://spressxai.com/pricing\">pricing page</a> for published plans, or book a call.")]
home_ld2 = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a.replace('<a href="https://spressxai.com/pricing">','').replace('</a>','')}} for q, a in HOMEFAQ]}
home = head("SpressXAI | AI voice agents, automation and websites in West Bengal", "AI voice agents in Bengali, Hindi and English, WhatsApp automation and websites for businesses in Kolkata, Medinipur, Siliguri, Howrah, Durgapur, Asansol, Haldia and across West Bengal.", BASE + "/", "", "art/SX-001.webp", [home_ld, home_ld2]) + nav("") + f'''
<main id="main">
<section class="scene hero" id="home" style="padding-top:140px"><img class="bg" src="art/SX-001.webp" alt="Pixel art ferry crossing a river beside a sunlit riverside town" fetchpriority="high" width="1800" height="1012"><div class="wrap"><p class="eyebrow"><i></i> AI voice and automation · West Bengal</p><h1>The phone rings. <em>Work goes on.</em></h1><p class="sub">SpressXAI builds AI receptionists that answer calls, qualify enquiries and book appointments in Bengali, Hindi and English.</p><div class="actions"><a class="button big" href="{CALL}">Book a call <span aria-hidden="true">↗</span></a><a class="button big glass" href="#examples">See an example</a></div></div><div class="hero-meta">বাংলা · हिन्दी · English</div></section>
<div class="ticker" aria-hidden="true"><div>{tick}{tick}</div></div>
<section><div class="wrap intro-grid"><p class="lead-statement rv">Small businesses do not lose customers to <em>competitors.</em> They lose them to a ringing phone nobody answered.</p><p class="copy rv">We build the thing that answers: a voice agent that books, qualifies and hands over, plus the WhatsApp and workflow automation that follows the call. One repeatable job first, then more.</p></div></section>
<section id="services" style="padding-top:0"><div class="wrap"><div class="sec-head"><div><p class="eyebrow"><i></i> Services</p><h2 class="rv">Start with the calls.<br><em>Connect what follows.</em></h2></div><p>When a customer calls, your team needs the next step to be clear. We connect the conversation to the calendar, inbox or CRM where work happens.</p></div>
<div class="cards4"><a class="card rv" href="blog/what-is-an-ai-voice-agent/"><img loading="lazy" src="art/SX-002.webp" alt="Pixel art flower seller answering a phone at a riverside market"><small>01</small><h3>AI voice agents</h3><p>Answer, qualify and book in three languages.</p></a><a class="card rv" href="blog/ai-receptionist-for-clinics-kolkata/"><img loading="lazy" src="art/SX-003.webp" alt="Pixel art evening counter with a customer chatting"><small>02</small><h3>Messaging automation</h3><p>WhatsApp replies that feel human, with a human behind them.</p></a><a class="card rv" href="blog/best-ai-automation-agency-in-west-bengal/"><img loading="lazy" src="art/SX-004.webp" alt="Pixel art desk-to-dispatch workflow scene"><small>03</small><h3>Workflow automation</h3><p>Records, reminders and handoffs that stay in sync.</p></a><a class="card rv" href="blog/best-website-design-agency-in-west-bengal/"><img loading="lazy" src="art/posts/SX-016.webp" alt="Pixel art open shop door"><small>04</small><h3>Websites and software</h3><p>A clear way for customers to enquire, book or buy.</p></a></div></div></section>
<section class="industries" id="industries"><div class="wrap"><div class="sec-head"><div><p class="eyebrow"><i></i> Industries</p><h2 class="rv">Built for the businesses<br><em>that run on the phone.</em></h2></div><p>Clinics, coaching centres, agents, restaurants and more. Every industry has its own repeat questions.</p></div><div class="ind-grid">{inds}</div></div></section>
<section class="scene band" id="examples"><img class="bg" loading="lazy" src="art/SX-006.webp" alt="Pixel art family arriving at a neighbourhood clinic front desk"><div class="wrap"><div><p class="eyebrow"><i></i> Example conversations</p><h2 class="rv">One call.<br><em>A clear next step.</em></h2></div><div class="convo glass"><fieldset class="opts"><legend class="sr-only">Choose a sample conversation</legend><label><input type="radio" name="ex" value="clinic" checked><span>Clinic</span></label><label><input type="radio" name="ex" value="coaching"><span>Coaching</span></label><label><input type="radio" name="ex" value="realestate"><span>Real estate</span></label></fieldset><div aria-live="polite"><p class="eyebrow" style="margin-bottom:8px">Illustrative example</p><h3 id="sx-title">Booking a clinic appointment</h3><div class="line"><span>Caller</span><p id="sx-caller">Can I book a check-up for Saturday morning?</p></div><div class="line"><span>Agent</span><p id="sx-agent">I can check Saturday's availability. Is this your first visit?</p></div><p class="outcome" id="sx-out">Next step: check the clinic's calendar, reserve an approved slot and pass the booking details to reception.</p></div></div></div></section>
<section class="scene" id="how" style="padding:120px 0"><img class="bg" loading="lazy" src="art/SX-005.webp" alt="Pixel art worktables in an open courtyard set up for planning, testing and rollout"><div class="wrap"><p class="eyebrow"><i></i> How it works</p><h2 class="rv">Start with one<br><em>repeatable job.</em></h2><div class="steps"><div class="step glass rv"><span>01 / Discovery</span><h3>Map the work</h3><p>Show us a typical call and what should happen after it. We agree where automation makes sense and when a person takes over.</p></div><div class="step glass rv"><span>02 / Build and test</span><h3>Try real scenarios</h3><p>We configure the agent around your approved answers, tools and languages. You test everyday calls, edge cases and handoffs before launch.</p></div><div class="step glass rv"><span>03 / Rollout</span><h3>Improve with use</h3><p>Start with a defined scope, review what comes through and adjust as your team sees where callers need more help.</p></div></div></div></section>
<section class="langs"><div class="wrap"><p class="eyebrow"><i></i> Three languages, one agent</p><div class="big rv"><span>বাংলা</span><span>हिन्दी</span><span>English</span></div><p>Callers switch languages mid-sentence. The agent follows, and we test it on real accents before launch.</p></div></section>
<section><div class="wrap"><div class="sec-head"><div><p class="eyebrow"><i></i> What we promise</p><h2 class="rv">Boring in the best way.</h2></div></div><div class="princ"><div class="rv"><h3>Honest handoff</h3><p>Anything urgent, upset or unclear goes to a person with the details attached.</p></div><div class="rv"><h3>Tested with real calls</h3><p>You ring it yourself, with awkward questions, before any customer does.</p></div><div class="rv"><h3>Runs on your tools</h3><p>Calendar, inbox, WhatsApp or CRM. We connect what you already use.</p></div></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head"><div><p class="eyebrow"><i></i> Where we work</p><h2 class="rv">Across West Bengal,<br><em>city by city.</em></h2></div><p>Local language, local names, local customers. Pick your city to see what we have written for it.</p></div><div class="city-grid">{cityc}</div></div></section>
<section class="studio"><div class="wrap studio-grid"><div><p class="eyebrow"><i></i> About the studio</p><h2 class="rv">Talk to the person<br><em>building it.</em></h2><p>SpressXAI is led by Ayan Nayak and works with businesses across West Bengal. Bring a workflow that keeps interrupting your team. Ayan will help you work out the smallest version worth testing.</p><a class="text-link" href="https://spressxai.com/about">About SpressXAI ↗</a></div><figure class="founder rv"><img loading="lazy" src="brand/ayan.jpg" alt="Ayan Nayak, founder of SpressXAI" width="1027" height="1278"><figcaption class="glass">Ayan Nayak · Founder</figcaption></figure></div></section>
<section><div class="wrap"><div class="sec-head"><div><p class="eyebrow"><i></i> Guides</p><h2 class="rv">Read before you<br><em>buy anything.</em></h2></div><a class="button big" style="background:var(--ink);color:#fff" href="blog/">All 200 guides</a></div><div class="pgrid">{latest}</div></div></section>
<section class="faq" style="padding-top:0"><div class="wrap faq-grid"><div><p class="eyebrow"><i></i> Before you start</p><h2>Good questions.</h2></div><div>{"".join(f'<details class="q"><summary>{q}</summary><p>{a}</p></details>' for q, a in HOMEFAQ)}</div></div></section>
<section class="scene cta" id="contact"><img class="bg" loading="lazy" src="art/SX-007.webp" alt="Pixel art golden-hour verandah overlooking rice fields in West Bengal"><div class="wrap"><p class="eyebrow"><i></i> Get in touch</p><h2>What happens when you miss a call?</h2><div class="actions"><a class="button big" href="{CALL}">Book a call <span aria-hidden="true">↗</span></a><a class="button big glass" href="{WA}">Chat on WhatsApp</a></div></div></section>
</main>''' + foot("")
write("index.html", home)
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>")
write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /gallery.html\nSitemap: {BASE}/sitemap.xml\n")
used = {p["imgid"] for p in POSTS}
print(len(POSTS), "posts;", len(used), "unique images;", len(urls), "urls")
