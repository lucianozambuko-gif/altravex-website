#!/usr/bin/env python3
"""Generates the static Altravex site. Shared header/footer, one template per page."""
import sys, os, hashlib, re
OUT = sys.argv[1]
def _ver():
    h = hashlib.sha1()
    for f in ("assets/css/site.css", "assets/js/site.js"):
        h.update(open(os.path.join(OUT, f), "rb").read())
    return h.hexdigest()[:8]
VER = _ver()

WA_NUM = "263777707983"
WA_DISPLAY = "+263 777 707 983"
EMAIL = "admin@altravex.co.zw"
def wa(msg="Hello Altravex, I'd like to discuss a project."):
    from urllib.parse import quote
    return f"https://wa.me/{WA_NUM}?text={quote(msg)}"

def note(t="Draft copy"):
    return ""

WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.87 9.87 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91A9.86 9.86 0 0 0 12.04 2zm0 18.15h-.01a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.23 8.23 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24 2.2 0 4.27.86 5.83 2.42a8.18 8.18 0 0 1 2.41 5.83c0 4.54-3.7 8.23-8.24 8.23zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.13-.15.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.13-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07s.89 2.4 1.01 2.56c.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.16-.47-.29z"/></svg>'

DIVS = [
    ("digital", "Altravex Digital", "AI automation and enterprise content management", "01"),
    ("technical", "Altravex Technical", "Electrical, control, automation and security systems", "02"),
    ("trade", "Altravex Trade", "Sourcing, supply and cross-border trade", "03"),
    ("intel", "Altravex Intel &amp; Investigations", "Due diligence and background verification", "04"),
]
COLORS = {"digital": "#1f5cff", "technical": "#c26a12", "trade": "#0f7466", "intel": "#6b2533"}

def geo(color="#1f2a48", opacity=0.10):
    """Angular line field echoing the ATX monogram's strokes."""
    lines = []
    for i in range(16):
        x = 60 + i * 38
        lines.append(f'<line x1="{x}" y1="700" x2="{x+300}" y2="0" />')
    for i in range(8):
        x = 360 + i * 46
        lines.append(f'<line x1="{x}" y1="0" x2="{x+330}" y2="700" />')
    return (f'<svg class="hero-geo" viewBox="0 0 800 700" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">'
            f'<g stroke="{color}" stroke-opacity="{opacity}" stroke-width="1.2" fill="none">{"".join(lines)}</g>'
            f'<path d="M520 560 L640 300 L700 300 L600 520 Z" fill="{color}" fill-opacity="{opacity*0.8}"/></svg>')

def header(active):
    def a(href, label, key):
        cls = ' class="active"' if key == active else ""
        return f'<a href="{href}"{cls}>{label}</a>'
    dd = "".join(f'<a href="{k}.html"><span class="swatch" style="background:{COLORS[k]}"></span>{n}</a>' for k, n, _, _ in DIVS)
    return f'''<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Altravex Corporation home"><img src="assets/img/logo-full.png" alt="Altravex Corporation"></a>
    <button class="menu-toggle" aria-label="Open menu" onclick="document.querySelector('.nav').classList.toggle('open')">&#9776;</button>
    <nav class="nav">
      {a("about.html", "About", "about")}
      <div class="dd">{a("index.html#divisions", "Our divisions", "divs" if active in COLORS else "")}<div class="dd-menu">{dd}</div></div>
      {a("index.html#approach", "Approach", "")}
      <a href="contact.html" class="btn-sm{' active' if active=='contact' else ''}">Contact us</a>
    </nav>
  </div>
</header>'''

MARQUEE = '''<div class="marquee" aria-label="Technologies we work with"><div class="track"><span>OpenText</span><span>Ajax Systems</span><span>Hikvision</span><span>Dahua</span><span>Texecom</span><span>IDEMIA</span><span>ZKTeco</span><span>n8n</span><span>WhatsApp Business API</span><span>OpenText</span><span>Ajax Systems</span><span>Hikvision</span><span>Dahua</span><span>Texecom</span><span>IDEMIA</span><span>ZKTeco</span><span>n8n</span><span>WhatsApp Business API</span></div></div>'''
FOOTER = f'''{MARQUEE}
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <img src="assets/img/logo-full-white.png" alt="Altravex Corporation">
        <p>A Zimbabwe-headquartered, multi-sector group delivering digital, technical, trade and intelligence capability across Southern Africa.</p>
      </div>
      <div><h4>Group</h4><ul><li><a href="about.html">About Altravex</a></li><li><a href="index.html#approach">Our approach</a></li><li><a href="index.html#partners">Partners</a></li><li><a href="technical.html#security">Security systems</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div><h4>Divisions</h4><ul>{"".join(f'<li><a href="{k}.html">{n.replace("Altravex ","")}</a></li>' for k,n,_,_ in DIVS)}</ul></div>
      <div><h4>Contact</h4><ul><li>Harare, Zimbabwe</li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{wa()}" target="_blank" rel="noopener">WhatsApp {WA_DISPLAY}</a></li></ul></div>
    </div>
    <div class="foot-base"><span>&copy; <span id="yr">2026</span> Altravex Corporation Private Limited. All rights reserved. <span class="ver">Site v8</span></span><span>South African affiliate Veritas Business Group (Pty) Ltd: launching soon</span></div>
  </div>
</footer>
<a class="wa-float" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WA_ICON}<span>WhatsApp us</span></a>
<script src="assets/js/site.js?v={VER}" defer></script>
<script>document.getElementById('yr').textContent=new Date().getFullYear();</script>'''

def cta(title="Tell us what you need to build, power or protect.", accent_msg=None):
    return f'''<section class="cta" style="padding:0"><div class="wrap">
  <h2>{title}</h2>
  <div class="actions"><a class="btn light arrow" href="contact.html">Start a conversation</a><a class="btn wa" href="{wa(accent_msg or "Hello Altravex, I'd like to discuss a project.")}" target="_blank" rel="noopener">{WA_ICON.replace('<svg','<svg width=18 height=18')} WhatsApp</a></div>
</div></section>'''

def place_top_marquee(content):
    """Puts the light brand strip inside the page header, right under the main buttons (or the intro text)."""
    strip = MARQUEE.replace('class="marquee"', 'class="marquee top"', 1)
    m = re.search(r'<div class="hero-actions">.*?</div>\n', content)
    if not m:
        m = re.search(r'<p class="lede">.*?</p>\n', content, re.S)
    if not m:
        return strip + "\n" + content
    return content[:m.end()] + "    " + strip + "\n" + content[m.end():]

def page(fname, title, desc, body_cls, active, content):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/logo-full.png">
<link rel="icon" type="image/png" href="assets/img/logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css?v={VER}">
<script>document.documentElement.classList.add("js")</script>
</head>
<body class="{body_cls}">
{header(active)}
<main>
{place_top_marquee(content)}
</main>
{FOOTER}
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)


PARTNERS = [
    ("opentext", "OpenText", "Enterprise information management", "Digital"),
    ("ajax", "Ajax Systems", "Wireless security and intruder alarms", "Technical"),
    ("hikvision", "Hikvision", "CCTV and access control", "Technical"),
]
def partner_logo(slug, name):
    """Uses the official logo file if it has been added to site/assets/img/partners/, else a neutral wordmark."""
    for ext in ("svg", "png", "webp", "jpg"):
        if os.path.exists(os.path.join(OUT, "assets/img/partners", f"{slug}.{ext}")):
            return f'<img src="assets/img/partners/{slug}.{ext}" alt="{name}" loading="lazy">'
    return f'<span class="wordmark wm-{slug}">{name}</span>'
def partners_block(slugs=None, title="Technology partners", intro="We work with established technology manufacturers, so what we install and deploy is supported for the long term."):
    items = [p for p in PARTNERS if slugs is None or p[0] in slugs]
    cards = "".join(f'<div class="partner"><div class="plogo">{partner_logo(k, n)}</div><p><strong>{n}</strong><br><span>{d}</span></p><span class="ptag">{dv}</span></div>' for k, n, d, dv in items)
    return f'''<section class="partners-sec" id="partners"><div class="wrap">
  <div class="section-head"><div><span class="eyebrow">Partnerships</span><h2>{title}</h2></div><p>{intro}</p></div>
  <div class="partners" style="--cols:{len(items)}">{cards}</div>
</div></section>'''

SECURITY = [
    ("Intruder alarms", "Wireless and wired intrusion detection, monitored and maintained.", ["Ajax Systems", "Texecom"]),
    ("CCTV and video surveillance", "IP camera systems, recording and remote viewing, designed around the risks on site.", ["Hikvision", "Dahua"]),
    ("Access control", "Card, PIN and biometric access for doors, gates and turnstiles, with audit trails.", ["Hikvision", "IDEMIA", "ZKTeco"]),
]
def security_block():
    cols = "".join(f'<div class="sec-col"><span class="sec-n">0{i+1}</span><h3>{h}</h3><p>{d}</p><ul class="brands">{"".join(f"<li>{b}</li>" for b in bs)}</ul></div>' for i, (h, d, bs) in enumerate(SECURITY))
    return f'''<section class="navy security" id="security"><div class="wrap">
  <div class="section-head"><div><span class="eyebrow" style="color:#e0a868">Security systems</span><h2>Protect people, sites and assets.</h2></div>
  <p style="color:#c3c9d6">We design, install and maintain integrated security systems using proven international brands, installed by the same electrical team that builds your power and control systems.</p></div>
  <div class="sec-grid">{cols}</div>
</div></section>'''

# ---------------- HOME ----------------
div_cards = "".join(f'''<a class="division-card c-{k}" href="{k}.html">
  <span class="idx">DIVISION {i}</span>
  <h3><small>{n.replace("Altravex ","")}</small>{t}</h3>
  <p>{blurb}</p>
  <span class="go arrow">Explore {n.replace("Altravex ","").replace(" &amp; Investigations","")} </span>
</a>''' for (k, n, t, i), blurb in zip(DIVS, [
    "AI and automation systems that remove manual work from daily operations, beginning with an audit of how the business actually runs.",
    "Our engineering heritage. Electrical, control and security systems built to the standards industrial and commercial sites demand.",
    "Connecting regional buyers with dependable suppliers, with the documentation discipline cross-border trade requires.",
    "Verified facts on the people and companies leaders deal with. Confidential, evidence-based reporting.",
]))

home = f'''
<div class="hero">
  {geo()}
  <div class="wrap">
    <span class="eyebrow">Altravex Corporation</span>
    <h1 class="verbs"><span class="verb">Building</span>, <span class="verb">powering</span> and <span class="verb">protecting</span> business across Southern Africa.</h1>
    <p class="lede">A multi-sector group with four specialist divisions, from the plant floor to the boardroom. World-class capability, delivered with local understanding, accountability and speed.</p>
    <div class="hero-actions"><a class="btn arrow" href="#divisions">Our divisions</a><a class="btn solid" style="--accent:var(--navy)" href="contact.html">Contact us</a></div>
  </div>
</div>


<section class="stats"><div class="wrap">
  <div class="stat"><b data-count="4">4</b><span>Specialist divisions</span></div>
  <div class="stat"><b data-count="10" data-suffix="+">10+</b><span>Years of engineering experience at the helm</span></div>
  <div class="stat"><b data-count="5">5</b><span>Sectors served</span></div>
  <div class="stat"><b data-count="2">2</b><span>Currencies quoted: USD and ZAR</span></div>
</div></section>
<section id="divisions">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">What we do</span><h2>Four divisions, one standard of delivery.</h2></div>
      <p>Each Altravex business is led by specialists in its field. All four share the same discipline: understand the operation first, then deliver only what moves the numbers.</p>
    </div>
  </div>
  <div class="wrap"><div class="divisions">{div_cards}</div></div>
</section>

<section class="mist">
  <div class="wrap split">
    <div><span class="eyebrow">Who we are</span></div>
    <div>
      <p class="big">Altravex was founded on a simple conviction: businesses in our region deserve world-class capability, delivered with local understanding, accountability and speed.</p>
      <p class="muted">Headquartered in Harare and serving clients across the region, we bring the same rigour to commissioning a control system, verifying a counterparty or automating a workflow.</p>
      <a class="textlink" href="about.html" style="--accent:var(--navy)"><span class="arrow">About the group </span></a>
    </div>
  </div>
</section>

<section id="approach" class="navy">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow" style="color:#9fb0d6">Why Altravex</span><h2>Audit first, then build.</h2></div>
      <p style="color:#c3c9d6">We diagnose before we prescribe, so every engagement is tied to measurable outcomes. Pricing is available in USD and ZAR for regional clients.</p>
    </div>
    <div class="pillars">
      <div><h3>Engineering-grade rigour</h3><p>Our leadership comes from the plant floor. We build, test and commission, rather than just advise.</p></div>
      <div><h3>One group, many capabilities</h3><p>Digital, technical, trade and intelligence services under one accountable roof.</p></div>
      <div><h3>Regional footprint</h3><p>Headquartered in Harare and working across the Zimbabwe and South Africa corridor, with a South African affiliate in development.</p></div>
      <div><h3>Audit-first methodology</h3><p>We diagnose before we prescribe, so every engagement is tied to measurable outcomes.</p></div>
      <div><h3>Compliance by design</h3><p>Structured for lawful, transparent operation in both Zimbabwe and South Africa.</p></div>
      <div><h3>USD and ZAR pricing</h3><p>Commercial terms that work for clients on both sides of the Limpopo.</p></div>
    </div>
  </div>
</section>

{partners_block()}
<section id="sectors" class="tight">
  <div class="wrap">
    <span class="eyebrow">Sectors we serve</span>
    <div class="sectors" style="margin-top:20px">
      <div><span>01</span>Government and public sector</div>
      <div><span>02</span>Corporate and enterprise</div>
      <div><span>03</span>Mining and industrial</div>
      <div><span>04</span>Financial and professional services</div>
      <div><span>05</span>SMEs and growth businesses</div>
    </div>
  </div>
</section>
{cta()}
'''
page("index.html", "Altravex Corporation | Building, powering and protecting business",
     "Altravex Corporation is a Zimbabwe-headquartered multi-sector group: Digital, Technical, Trade, and Intel & Investigations.",
     "", "home", home)

# ---------------- ABOUT ----------------
about = f'''
<div class="hero">
  {geo()}
  <div class="wrap">
    <span class="eyebrow">About the group</span>
    <h1>A multi-sector group built on technical depth.</h1>
    <p class="lede">Altravex Corporation Private Limited is a Zimbabwe-headquartered group operating across four specialist divisions: digital and AI automation, technical and engineering services, trade, and intelligence and investigations.</p>
  </div>
</div>

<section>
  <div class="wrap split">
    <div><span class="eyebrow">Our story</span></div>
    <div>
      <p class="big">Our work spans the full chain from the plant floor to the boardroom.</p>
      <p class="muted">We were founded on a simple conviction: that businesses in our region deserve world-class capability delivered with local understanding, accountability and speed. The same discipline that goes into commissioning a control system, verifying a counterparty or automating a workflow goes into everything we deliver.</p>
      <p class="muted">We operate from Harare and serve clients across the region. Our South African affiliate, Veritas Business Group (Pty) Ltd, is being established to extend that reach.</p>
    </div>
  </div>
</section>

<section class="mist tight">
  <div class="wrap">
    <div class="pillars" style="grid-template-columns:1fr 1fr">
      <div style="border-right:1px solid var(--line)"><span class="eyebrow">Our mission</span><p class="big" style="font-family:var(--display);font-size:1.45rem;line-height:1.35;color:var(--navy)">To give organisations dependable technical, digital and strategic capability, so they can grow with confidence and operate with certainty.</p></div>
      <div style="padding-left:36px"><span class="eyebrow">Our vision</span><p class="big" style="font-family:var(--display);font-size:1.45rem;line-height:1.35;color:var(--navy)">To be the most trusted multi-sector partner for business and institutions in Southern Africa, and a bridge to global opportunity.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap split">
    <div><span class="eyebrow">Leadership</span><h2>Led by an engineer-founder.</h2>
      <div class="founder-mark" aria-hidden="true"><span>TK</span><small>Founder &amp; MD</small></div></div>
    <div>
      <h3 style="font-weight:500;margin-bottom:.2em">Trev Kamukapa</h3>
      <p class="muted" style="margin-bottom:1.6em">Founder and Managing Director</p>
      <p>Trev brings over a decade of hands-on experience in electrical installation, control systems and industrial automation. He holds N6-level qualifications in Industrial Electronics, Control Systems and Electrotechnics, and previously served as Head of Technicians at Nanotech Corporation.</p>
      <p class="muted">He built Altravex from the ground up, from brand and structure to compliance across Zimbabwe and South Africa.</p>
    </div>
  </div>
</section>

{partners_block()}
<section class="navy">
  <div class="wrap">
    <div class="section-head"><div><span class="eyebrow" style="color:#9fb0d6">Group structure</span><h2>One accountable group.</h2></div>
    <p style="color:#c3c9d6">Four specialist divisions under Altravex Corporation Private Limited, headquartered in Harare. A South African affiliate, Veritas Business Group (Pty) Ltd, is launching soon.</p></div>
    <div class="pillars" style="grid-template-columns:repeat(4,1fr)">
      {"".join(f'<div style="border-top:3px solid {COLORS[k]};padding-left:24px;padding-right:24px"><span style="font-size:.78rem;letter-spacing:.16em;color:#8a93a3">DIVISION {i}</span><h3 style="margin-top:14px">{n.replace("Altravex ","")}</h3><p>{t}</p><a class="textlink" style="--accent:#fff;margin-top:14px" href="{k}.html"><span class="arrow">Visit </span></a></div>' for k,n,t,i in DIVS)}
    </div>
  </div>
</section>
{cta()}
'''
page("about.html", "About | Altravex Corporation", "Who we are, our mission and vision, and the engineer-founder behind Altravex Corporation.", "", "about", about)


def _net():
    import random; random.seed(4)
    pts=[(40,60),(150,30),(260,80),(90,170),(210,190),(320,150),(150,280),(290,290),(40,300)]
    edges=[(0,1),(1,2),(0,3),(1,4),(2,5),(3,4),(4,5),(3,6),(4,7),(6,7),(5,7),(6,8),(3,8)]
    l="".join(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}"/>' for a,b in edges)
    c="".join(f'<circle cx="{x}" cy="{y}" r="{7 if i in (4,) else 4}" {"fill=\"var(--accent)\"" if i in (4,2,6) else "fill=\"#fff\""}/>' for i,(x,y) in enumerate(pts))
    return f'<g stroke="#c5cbd6" stroke-width="1.2">{l}</g><g stroke="var(--accent)" stroke-width="1.5">{c}</g>'
def _circuit():
    return ('<g fill="none" stroke="#c5cbd6" stroke-width="1.4">'
      '<path d="M20 60 H120 V140 H220 V60 H340"/><path d="M20 200 H80 V260 H200 V200 H340"/><path d="M120 140 V200"/><path d="M220 140 V260"/>'
      '<path d="M260 60 v-14 m0 14 v14" /><rect x="150" y="185" width="40" height="30"/></g>'
      '<g fill="none" stroke="var(--accent)" stroke-width="2"><path d="M20 60 H120 V140 H220"/><circle cx="220" cy="140" r="6" fill="var(--accent)"/></g>'
      '<g fill="#c5cbd6"><circle cx="120" cy="60" r="3"/><circle cx="80" cy="200" r="3"/><circle cx="200" cy="260" r="3"/><circle cx="340" cy="60" r="3"/><circle cx="340" cy="200" r="3"/></g>')
def _route():
    return ('<g fill="none" stroke="#c5cbd6" stroke-width="1.2" stroke-dasharray="3 5"><path d="M60 70 C 140 120, 120 220, 260 270"/><path d="M60 70 C 200 60, 260 140, 300 120"/></g>'
      '<path d="M60 70 C 140 120, 120 220, 260 270" fill="none" stroke="var(--accent)" stroke-width="2"/>'
      '<g font-family="Inter,sans-serif" font-size="12" fill="#5b6679" letter-spacing="1.5">'
      '<circle cx="60" cy="70" r="7" fill="var(--accent)"/><text x="76" y="66">HARARE</text>'
      '<circle cx="260" cy="270" r="7" fill="#fff" stroke="var(--accent)" stroke-width="2"/><text x="160" y="300">JOHANNESBURG</text>'
      '<circle cx="300" cy="120" r="4" fill="#c5cbd6"/><text x="250" y="108" fill="#8a93a3">REGIONAL</text></g>'
      '<circle class="route-dot" r="4" fill="var(--accent)"/>')
def _intel():
    rows="".join(f'<line x1="20" y1="{40+i*28}" x2="{340-(i*37)%140}" y2="{40+i*28}" stroke="{"var(--accent)" if i==4 else "#c5cbd6"}" stroke-width="{3 if i==4 else 1.2}"/>' for i in range(9))
    return rows+'<rect x="20" y="20" width="320" height="270" fill="none" stroke="#c5cbd6"/>'
MOTIFS={k:f'<svg class="motif" viewBox="0 0 360 320" aria-hidden="true">{f()}</svg>' for k,f in
        (("digital",_net),("technical",_circuit),("trade",_route),("intel",_intel))}

# ---------------- DIVISION PAGES ----------------
def division(key, num, name, tagline, h1, lede, intro_big, intro, services, steps, extra, cta_title, wa_msg, title, desc):
    svc = "".join(f'<li><span class="n">{i+1:02d}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(services))
    stp = "".join(f'<div><h4>{h}</h4><p>{p}</p></div>' for h, p in steps)
    others = "".join(f'<a class="division-card c-{k}" style="min-height:240px" href="{k}.html"><span class="idx">DIVISION {i}</span><h3 style="margin-top:30px;font-size:1.25rem"><small>{n.replace("Altravex ","")}</small>{t}</h3><span class="go arrow">Explore </span></a>' for k, n, t, i in DIVS if k != key)
    c = f'''
<div class="div-hero">
  {geo("#ffffff" if key in ("digital","intel") else "#141c33", 0.07)}
  <div class="wrap">
    <div class="crumb"><a href="index.html">Altravex Corporation</a> &nbsp;/&nbsp; <a href="index.html#divisions">Divisions</a> &nbsp;/&nbsp; {name.replace("Altravex ","")}</div>
    <span class="num">DIVISION {num}</span><br>
    <span class="eyebrow" style="margin-top:14px">{name}</span>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
    <div class="hero-actions"><a class="btn solid arrow" href="contact.html?division={key}">Talk to the {name.replace("Altravex ","").replace(" &amp; Investigations","")} team</a></div>
  </div>
</div>
<section>
  <div class="wrap split">
    <div><span class="eyebrow">{tagline}</span>{MOTIFS[key]}</div>
    <div><p class="big">{intro_big}</p><p class="muted">{intro}</p></div>
  </div>
</section>
<section class="mist">
  <div class="wrap">
    <div class="section-head"><div><span class="eyebrow">Services</span><h2>What we deliver.</h2></div><p></p></div>
    <ul class="services">{svc}</ul>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="section-head"><div><span class="eyebrow">How we work</span><h2>{steps[0][0] == "Audit" and "Audit first, then build." or "A disciplined process."}</h2></div><p>A clear sequence, agreed up front, so you know what happens at each stage and what you receive.</p></div>
    <div class="steps">{stp}</div>
  </div>
</section>
{extra}
<section class="tight mist">
  <div class="wrap"><span class="eyebrow" style="color:var(--slate)">Other Altravex divisions</span>
  <div class="divisions" style="grid-template-columns:repeat(3,1fr);margin-top:14px">{others}</div></div>
</section>
{cta(cta_title, wa_msg)}
'''
    page(f"{key}.html", title, desc, f"div-{key}", key, c)

division("digital", "01", "Altravex Digital", "AI automation and ECM",
    "Automation that removes manual work from how your business actually runs.",
    "We design and deploy AI and automation systems for daily operations, from workflow automation and WhatsApp customer channels to enterprise content management and team training.",
    "We start with an audit of how the business really operates, then automate only what will move the numbers.",
    "No off-the-shelf bots for their own sake. Every system is mapped to a real process, a measurable saving and a team that knows how to run it once we hand over.",
    [("AI automation and workflow deployment", "End-to-end workflows built on n8n that connect your systems, move data and handle routine decisions, so your people can focus on the work that needs them."),
     ("WhatsApp Business API solutions", "Customer service, notifications and sales conversations on the channel your customers already use, connected to your back-office systems."),
     ("Enterprise content management", "OpenText ECM deployment and configuration for controlled, searchable, auditable records and document workflows."),
     ("Corporate AI and automation training", "Practical programmes that give teams and leaders the skills to use AI and automation safely and productively.")],
    [("Audit", "We map how work actually flows today: systems, handoffs and where time is lost."),
     ("Design", "We recommend the few automations with the clearest return, and agree the measures up front."),
     ("Build", "We deploy, integrate and test against real data and real users."),
     ("Train and support", "We hand over with training, documentation and ongoing support.")],
    partners_block(["opentext"], "Built on OpenText", "For enterprise content management we deploy and configure OpenText, a global leader in information management."),
    "Find out where automation would move your numbers.",
    "Hello Altravex Digital, I'd like to discuss an automation audit.",
    "Altravex Digital | AI automation, WhatsApp Business API and ECM",
    "AI automation with n8n, WhatsApp Business API solutions, OpenText enterprise content management and corporate AI training.")

division("technical", "02", "Altravex Technical", "Electrical, control and automation",
    "Electrical, control and security systems, built to industrial standard.",
    "Our engineering heritage. We deliver electrical installation, control systems, industrial automation and integrated security for industrial, mining and commercial sites, and keep them running.",
    "Our leadership comes from the plant floor. We build, test and commission, rather than just advise.",
    "From a single distribution board to a plant-wide control system, the work is planned, documented and tested to the standards industrial and commercial sites demand.",
    [("Electrical installation", "Industrial and commercial electrical installation, from power distribution to final connections, delivered safely and to standard."),
     ("Control systems design and commissioning", "Design, panel build, programming and commissioning of control systems that are documented and maintainable."),
     ("Industrial automation", "Automation of machines and processes to improve throughput, consistency and safety on site."),
     ("Security systems", "Intruder alarms, CCTV and access control from Ajax Systems, Texecom, Hikvision, Dahua, IDEMIA and ZKTeco, designed, installed and maintained."),
     ("Technical support and maintenance", "Planned and reactive maintenance and fault-finding that keep your equipment and systems available.")],
    [("Survey", "Site inspection and a clear scope of the existing installation and requirements."),
     ("Design", "Drawings, specifications and a bill of materials you can sign off."),
     ("Install and commission", "Installation, testing and commissioning, with documentation handed over."),
     ("Maintain", "Support and maintenance to keep equipment running and safe.")],
    security_block() + partners_block(["ajax", "hikvision"], "Security technology partners", "Our security installations are built on established manufacturers with strong local support."),
    "Planning an installation, security upgrade or automation project?",
    "Hello Altravex Technical, I'd like to discuss an electrical, security or automation project.",
    "Altravex Technical | Electrical, control, automation and security systems",
    "Electrical installation, control systems, industrial automation, and security systems: intruder alarms, CCTV and access control (Ajax, Texecom, Hikvision, Dahua, IDEMIA, ZKTeco).")

division("trade", "03", "Altravex Trade", "Sourcing, supply and cross-border trade",
    "Dependable supply across the Zimbabwe and South Africa corridor.",
    "We connect regional buyers with dependable suppliers and partners, with the compliance and documentation discipline that cross-border trade requires.",
    "Reliable sourcing is less about finding a supplier and more about trusting one.",
    "We draw on the group's regional network to source products and equipment, introduce vetted partners and keep the paperwork right at every border.",
    [("Product and equipment sourcing", "Locating the right products and equipment at the right specification, price and lead time."),
     ("Supplier and partner introductions", "Introductions to dependable suppliers and partners in the region, checked before you commit."),
     ("Trade documentation and compliance support", "Support with the documentation and compliance steps that cross-border shipments require."),
     ("Zimbabwe and South Africa corridors", "Practical, on-the-ground knowledge of the ZW–SA trade routes, with pricing available in USD and ZAR.")],
    [("Requirement", "We confirm the specification, quantities, budget and timeline."),
     ("Source and verify", "We identify suppliers and check that they are who they say they are."),
     ("Document", "We prepare and check the trade documentation needed to move goods."),
     ("Deliver", "We coordinate through to delivery and handover.")],
    "", "Need something sourced, or a supplier you can trust?",
    "Hello Altravex Trade, I'd like help with sourcing.",
    "Altravex Trade | Sourcing, supply and cross-border trade",
    "Product and equipment sourcing, supplier introductions and trade documentation across the Zimbabwe and South Africa corridors.")

division("intel", "04", "Altravex Intel &amp; Investigations", "Due diligence and verification",
    "Decisions are only as good as the information behind them.",
    "We give leaders verified facts on the people and companies they deal with, through corporate due diligence, background verification and counterparty vetting.",
    "Confidential, evidence-based reporting for decisions that carry real risk.",
    "Every engagement is handled with discretion, conducted lawfully, and reported with a clear distinction between what is verified and what is not.",
    [("Corporate due diligence", "Structured review of a company's standing, ownership and history before you invest, partner or contract."),
     ("Background verification", "Verification of the identity, qualifications and history of individuals you are about to appoint or trust."),
     ("Counterparty and partner vetting", "Assessment of suppliers, agents and partners before you commit money or reputation."),
     ("Confidential, evidence-based reporting", "Clear written findings, sourced and graded, delivered only to those who need to know.")],
    [("Brief", "A confidential discussion of the decision and the questions that matter."),
     ("Scope", "Agreed scope, sources and timeline, within the law in each jurisdiction."),
     ("Investigate", "Collection and verification of information from lawful sources."),
     ("Report", "A clear, evidence-based report and a debrief with the decision-maker.")],
    f'''<section class="navy tight"><div class="wrap split"><div><span class="eyebrow" style="color:#c9a3ab">Confidentiality</span></div><div><p class="big">Enquiries to this division are handled in confidence. {note("Confirm wording")}</p><p class="muted">Share only what you are comfortable with in a first message. We will arrange a private conversation to understand the brief.</p></div></div></section>''',
    "Facing a decision that depends on who you are dealing with?",
    "Hello Altravex, I'd like a confidential conversation about a due diligence matter.",
    "Altravex Intel & Investigations | Due diligence and background verification",
    "Corporate due diligence, background verification, counterparty vetting and confidential evidence-based reporting.")

# ---------------- CONTACT ----------------
opts = "".join(f'<option value="{k}">{n}</option>' for k, n, _, _ in DIVS)
contact = f'''
<div class="hero">
  {geo()}
  <div class="wrap">
    <span class="eyebrow">Contact</span>
    <h1>Let's talk about what you need.</h1>
    <p class="lede">Tell us a little about your organisation and the problem you are solving. We will route it to the right division and respond promptly.</p>
  </div>
</div>
<section>
  <div class="wrap contact-grid">
    <div>
      <ul class="contact-list">
        <li><span class="k">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span class="k">WhatsApp</span><a href="{wa()}" target="_blank" rel="noopener">{WA_DISPLAY}</a></li>
        <li><span class="k">Head office</span>Harare, Zimbabwe<br><span class="muted" style="font-size:.92rem">Meetings by appointment</span></li>
        <li><span class="k">South Africa</span>Veritas Business Group (Pty) Ltd<br><span class="muted" style="font-size:.92rem">Affiliate launching soon</span></li>
      </ul>
      <a class="btn wa" style="margin-top:32px" href="{wa()}" target="_blank" rel="noopener">{WA_ICON.replace('<svg','<svg width=18 height=18')} Chat on WhatsApp</a>
    </div>
    <div>
      <form class="form" id="enquiry" onsubmit="return sendEnquiry(event)">
        <div><label for="f-name">Full name</label><input id="f-name" name="name" required></div>
        <div><label for="f-org">Organisation</label><input id="f-org" name="org"></div>
        <div><label for="f-email">Email</label><input id="f-email" name="email" type="email" required></div>
        <div><label for="f-phone">Phone or WhatsApp</label><input id="f-phone" name="phone"></div>
        <div class="full"><label for="f-div">Division</label><select id="f-div" name="division"><option value="">General enquiry</option>{opts}</select></div>
        <div class="full"><label for="f-msg">How can we help?</label><textarea id="f-msg" name="message" required></textarea></div>
        <div class="full actions">
          <button class="btn solid" style="--accent:var(--navy)" type="submit" data-via="email">Send by email</button>
          <button class="btn wa" type="submit" data-via="whatsapp">Send via WhatsApp</button>
        </div>
        <p class="full muted" style="font-size:.85rem;margin:0">The form opens your email app or WhatsApp with your message filled in, ready to send.</p>
      </form>
    </div>
  </div>
</section>
<script>
(function(){{
  var p=new URLSearchParams(location.search).get('division'); if(p) document.getElementById('f-div').value=p;
}})();
var via='email';
document.querySelectorAll('#enquiry button').forEach(function(b){{b.addEventListener('click',function(){{via=b.dataset.via;}});}});
function sendEnquiry(e){{
  e.preventDefault(); var f=e.target, d=f.division.options[f.division.selectedIndex].text;
  var body='Name: '+f.name.value+'\\nOrganisation: '+f.org.value+'\\nEmail: '+f.email.value+'\\nPhone: '+f.phone.value+'\\nDivision: '+d+'\\n\\n'+f.message.value;
  if(via==='whatsapp') window.open('https://wa.me/{WA_NUM}?text='+encodeURIComponent(body),'_blank');
  else location.href='mailto:{EMAIL}?subject='+encodeURIComponent('Website enquiry: '+d)+'&body='+encodeURIComponent(body);
  return false;
}}
</script>
'''
page("contact.html", "Contact | Altravex Corporation", "Contact Altravex Corporation by email at admin@altravex.co.zw or on WhatsApp.", "", "contact", contact)
page("404.html", "Page not found | Altravex Corporation", "Page not found.", "", "", f'''<div class="hero">{geo()}<div class="wrap"><span class="eyebrow">404</span><h1>We couldn't find that page.</h1><p class="lede">It may have moved. Try the home page or one of our divisions.</p><div class="hero-actions"><a class="btn arrow" href="index.html">Home</a><a class="btn" href="contact.html">Contact us</a></div></div></div>''')
print("built")
