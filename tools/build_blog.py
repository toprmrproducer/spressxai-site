import os, json, html, datetime, sys
sys.path.insert(0, os.path.dirname(__file__))
from posts_a import A
from posts_b import B
BASE = os.environ.get("SITE_BASE", "https://toprmrproducer.github.io/spressxai-site").rstrip("/")
PUB = os.path.join(os.path.dirname(__file__), "..", "public")
DROP = {x for x in [p[1] for p in A + B] if x.startswith("small-") or x in ("whatsapp-vs-voice-agent",)}
POSTS = [p for p in A + B if p[1] not in DROP]
assert len(POSTS) == 100, len(POSTS)
E = html.escape
CALL = "https://calendly.com/ayannaayak/30min"
INTRO = {
 "Clinics": "Patients call when they are worried, busy or both. A clinic that picks up fast and books clearly earns trust before the first hello.",
 "Coaching": "Admission season is a flood of calls, and most land when your team is mid-class. Every missed ring is a student who tried the next centre.",
 "Real estate": "Property leads go cold in hours, not days. The agent who answers first and books the visit usually wins the conversation.",
 "Restaurants": "Bookings, orders and menu questions arrive at the worst time: the dinner rush. Automation covers the phone so your team covers the tables.",
 "Salons and spas": "Your hands are busy with a client, so the phone rings out. Bookings are lost between the foils and the blow-dryer.",
 "Hotels and homestays": "Travellers message several places at once and book with whoever replies first. Speed and a warm tone decide a lot.",
 "Schools and colleges": "Parents and students ask the same questions every season. Answer them once, well, and let automation repeat it.",
 "Gyms and studios": "Most people decide to join on a motivated evening, then lose the nerve by morning. Fast replies catch them in time.",
 "Professional services": "Your time is the product. Every call spent on repeat questions is time away from paid work.",
 "Home services": "When something breaks, people call the first number that picks up. If you are on a ladder, that is not you.",
 "AI voice basics": "AI phone agents sound mysterious until you see how simple the job really is. Here is the plain-English version.",
}
HOW = ("SpressXAI builds voice agents that speak Bengali, Hindi and English, and WhatsApp automation that works alongside them. "
       "We start with one job, test it with realistic calls, and connect it to the calendar or inbox your team already uses. "
       "If a caller needs a person, the agent hands over with the details so nobody repeats themselves.")
def slugify(c): return c.lower().replace(" and ","-").replace(" ","-")
def page(title, desc, canonical, depth, body, ld, nav_prefix):
    up = "../" * depth
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canonical}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="article"><meta property="og:url" content="{canonical}">
<link rel="icon" href="{up}brand/favicon.png"><link rel="stylesheet" href="{up}site.css"><link rel="stylesheet" href="{up}blog.css">
<script type="application/ld+json">{json.dumps(ld)}</script></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="mast wrap"><a class="brand" href="{up}index.html"><img src="{up}brand/wordmark.png" alt="SpressXAI home" width="1100" height="221"></a>
<nav aria-label="Primary"><a href="{up}index.html#services">Services</a><a href="{up}blog/">Blog</a><a href="{up}index.html#examples">Examples</a></nav>
<a class="mast-cta" href="{CALL}">Book a call <span aria-hidden="true">↗</span></a></header>
<main id="main">{body}</main>
<footer class="wrap blog-foot"><p>SpressXAI · AI voice agents and automation for West Bengal businesses · <a href="{CALL}">Book a call</a> · <a href="https://wa.me/918389848615">WhatsApp</a></p></footer>
</body></html>'''
def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w").write(content)
today = datetime.date.today().isoformat()
bycat = {}
for p in POSTS: bycat.setdefault(p[0], []).append(p)
urls = [BASE + "/", BASE + "/blog/"]
for cat, posts in bycat.items():
    for (c, slug, title, ans, tips) in posts:
        rel = [q for q in bycat[c] if q[1] != slug][:3]
        faq = [(title, ans), ("Can my team take over when needed?", "Yes. You set the rules for when the agent hands over, and the caller's details go with them so nobody starts again."), ("How do I try this for my business?", "Book a short call. We will pick the smallest useful version and test it with real calls before anything goes live.")]
        steps = "".join(f"<h2>{i+1}. {E(h)}</h2><p>{E(t)}</p><p>{E(MORE[i%len(MORE)])}</p>" for i,(h,t) in enumerate(tips)) if False else ""
        sec = ""
        for i,(h,t) in enumerate(tips):
            sec += f"<h2>{i+1}. {E(h)}</h2><p>{E(t)}</p>"
        body = f'''<article class="post wrap"><p class="eyebrow"><i></i> <a href="../">{E(c)}</a></p>
<h1>{E(title)}</h1>
<p class="lede"><strong>Short answer:</strong> {E(ans)}</p>
<p>{E(INTRO[c])}</p>
<h2>Why it matters</h2><p>People rarely wait. If nobody answers, they try the next name on the list (and they usually do not call back).</p>
<p>The fix is not working longer hours. It is making sure every call and message gets a useful reply, every time.</p>
{sec}
<h2>How SpressXAI helps</h2><p>{E(HOW)}</p>
<p><a class="button" href="{CALL}">Book a call <span aria-hidden="true">↗</span></a></p>
<h2>Quick questions</h2>{"".join(f"<h3>{E(q)}</h3><p>{E(a)}</p>" for q,a in faq)}
<h2>Keep reading</h2><ul class="related">{"".join(f'<li><a href="../{r[1]}/">{E(r[2])}</a></li>' for r in rel)}</ul></article>'''
        canon = f"{BASE}/blog/{slug}/"
        ld = [{"@context":"https://schema.org","@type":"Article","headline":title,"description":ans,"datePublished":today,"author":{"@type":"Person","name":"Ayan Nayak"},"publisher":{"@type":"Organization","name":"SpressXAI"},"mainEntityOfPage":canon},
              {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]
        write(f"{PUB}/blog/{slug}/index.html", page(f"{title} | SpressXAI", ans[:155], canon, 2, body, ld, ""))
        urls.append(canon)
lis = ""
for cat, posts in bycat.items():
    lis += f'<h2>{E(cat)}</h2><ul class="related">' + "".join(f'<li><a href="./{p[1]}/">{E(p[2])}</a></li>' for p in posts) + "</ul>"
write(f"{PUB}/blog/index.html", page("SpressXAI Blog | AI voice agents and automation for West Bengal businesses", "Practical guides on AI voice agents, WhatsApp automation and booking for clinics, coaching, real estate, restaurants and more.", BASE + "/blog/", 1,
  f'<section class="post wrap"><p class="eyebrow"><i></i> Blog</p><h1>Guides for busy local businesses</h1><p class="lede">100 plain-English answers on voice agents, WhatsApp and booking automation.</p>{lis}</section>', {"@context":"https://schema.org","@type":"Blog","name":"SpressXAI Blog"}, ""))
write(f"{PUB}/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>")
write(f"{PUB}/robots.txt", f"User-agent: *\nAllow: /\nDisallow: /gallery.html\nSitemap: {BASE}/sitemap.xml\n")
print(len(POSTS), "posts,", len(urls), "urls")
